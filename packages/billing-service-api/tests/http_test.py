#!/usr/bin/env python3
"""HTTP tests for the billing service: python3 tests/http_test.py

Runs the real handlers under `ailang serve-api` against local stand-ins for
Google's signing keys, Firestore and Stripe. Nothing leaves this machine. The
packages are copied to a temporary folder, where the two fixed upstream
addresses are pointed at the stand-ins. Set AILANG to test another binary.
"""
import base64, hashlib, hmac, json, os, pathlib, shutil, socket, subprocess, sys, tempfile, threading, time
import urllib.error, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PACKAGES = pathlib.Path(__file__).resolve().parents[2]
NEEDED = ["billing-service-api", "billing-entitlements", "billing-proposals", "billing-store", "billing-stripe",
          "config", "firebase-auth", "firestore", "gcp-auth", "http-helpers"]
AILANG = os.environ.get("AILANG", "ailang")
PROJECT = "test-project"
docs, stripe_calls, certs = {}, [], {}


class Upstream(BaseHTTPRequestHandler):
    def log_message(self, *args): pass

    def reply(self, status, value):
        data = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def body(self): return self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()

    def do_GET(self):
        if self.path == "/keys": return self.reply(200, certs)
        name = self.path.split("/documents/")[-1]
        if name in docs: return self.reply(200, {"fields": docs[name]})
        self.reply(404, {"error": "missing"})

    def do_PATCH(self):
        docs[self.path.split("/documents/")[-1].split("?")[0]] = json.loads(self.body())["fields"]
        self.reply(200, {})

    def do_POST(self):
        form = urllib.parse.parse_qs(self.body(), keep_blank_values=True)
        stripe_calls.append((self.path, form))
        if self.path.endswith("/customers"):
            return self.reply(200, {"id": "cus_" + form["metadata[principalId]"][0]})
        self.reply(200, {"id": "cs_1", "url": "https://stripe.test/" + form["customer"][0], "expires_at": 1})


def b64(raw): return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def make_key(folder, name):
    key, cert = folder / f"{name}.key", folder / f"{name}.crt"
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-subj", "/CN=test",
                    "-keyout", key, "-out", cert], check=True, capture_output=True)
    return key, cert.read_text()


def token(key, uid, alg="RS256", kid="k1", **claims):
    now = int(time.time())
    body = {"iss": f"https://securetoken.google.com/{PROJECT}", "aud": PROJECT, "sub": uid,
            "email": f"{uid}@example.com", "iat": now, "exp": now + 600, **claims}
    signed = b64(json.dumps({"alg": alg, "kid": kid}).encode()) + "." + b64(json.dumps(body).encode())
    if alg == "none": return signed + "."
    if alg == "HS256": return signed + "." + b64(hmac.new(certs["k1"].encode(), signed.encode(), hashlib.sha256).digest())
    return signed + "." + b64(subprocess.run(["openssl", "dgst", "-sha256", "-sign", key], input=signed.encode(),
                                             check=True, capture_output=True).stdout)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


failed = 0


def check(name, ok, detail=""):
    global failed
    print(("  ok   " if ok else "  FAIL ") + name + ("" if ok else f"  <- {detail}"))
    failed += not ok


def main():
    folder = pathlib.Path(tempfile.mkdtemp(prefix="billing-http-"))
    server = None
    try:
        good, certs["k1"] = make_key(folder, "good")
        other, _ = make_key(folder, "other")
        upstream = ThreadingHTTPServer(("127.0.0.1", 0), Upstream)
        threading.Thread(target=upstream.serve_forever, daemon=True).start()
        up = f"127.0.0.1:{upstream.server_port}"
        for name in NEEDED: shutil.copytree(PACKAGES / name, folder / name)
        for path, old, new in [
            ("firebase-auth/firebase_jwt.ail", "https://www.googleapis.com/robot/v1/metadata/x509/securetoken@system.gserviceaccount.com", f"http://{up}/keys"),
            ("billing-stripe/stripe_customer.ail", "https://api.stripe.com", f"http://{up}"),
            ("billing-stripe/stripe_checkout.ail", "https://api.stripe.com", f"http://{up}"),
            ("billing-stripe/stripe_portal.ail", "https://api.stripe.com", f"http://{up}")]:
            text = (folder / path).read_text()
            if old not in text: sys.exit(f"{path} no longer contains {old}; refusing to run against the real service")
            (folder / path).write_text(text.replace(old, new))
        app = folder / "billing-service-api"
        env = {**os.environ, "GOOGLE_CLOUD_PROJECT": PROJECT, "FIRESTORE_DATABASE": "test", "FIRESTORE_EMULATOR_HOST": up,
               "STRIPE_SECRET_KEY": "sk_test_local", "STRIPE_WEBHOOK_SECRET": "whsec_local", "BILLING_PLAN_CATALOG": "[]",
               "STRIPE_PRICE_MAP": "price_1=pro_monthly", "AILANG_NO_TRACE": "1"}
        subprocess.run([AILANG, "lock"], cwd=app, env=env, check=True, capture_output=True)
        lock = json.loads((app / "ailang.lock").read_text())
        for name in ["sunholo/firebase_auth", "sunholo/billing_stripe"]:
            if not any(p["name"] == name and p["source"] == "path" for p in lock["packages"]):
                sys.exit(f"{name} is not the local copy; refusing to run against the real service")
        port = free_port()
        log = open(folder / "server.log", "w")
        server = subprocess.Popen([AILANG, "serve-api", "--routes-only", "--no-introspection", "--bind", "127.0.0.1",
                                   "--caps", "Net,FS,Env,IO,Clock", "--port", str(port), "."],
                                  cwd=app, env=env, stdout=log, stderr=log)

        def call(method, path, bearer=None, body=None):
            data = None if body is None else (body if isinstance(body, str) else json.dumps(body)).encode()
            req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data, method=method)
            if bearer: req.add_header("Authorization", "Bearer " + bearer)
            try:
                with urllib.request.urlopen(req, timeout=10) as r: return r.status, r.read().decode()
            except urllib.error.HTTPError as e: return e.code, e.read().decode()

        for _ in range(100):
            try: call("GET", "/billing/config"); break
            except OSError: time.sleep(0.2)
        else: sys.exit("server did not start:\n" + (folder / "server.log").read_text()[-3000:])

        alice, bob = token(good, "alice"), token(good, "bob")
        urls = {"successUrl": "https://site.test/ok", "cancelUrl": "https://site.test/no"}
        routes = [("POST", "/billing/checkout-session", {"priceId": "price_1", **urls}),
                  ("POST", "/billing/portal-session", {"returnUrl": "https://site.test/"}),
                  ("GET", "/billing/me/entitlements?period=2026_12", None),
                  ("POST", "/billing/proposals", {"targetPlan": "pro_monthly", "requestId": "p1"}),
                  ("POST", "/billing/proposals/p1/approval-link", urls),
                  ("GET", "/billing/proposals/p1", None)]
        now = int(time.time())
        refused = {"no token": None, "garbage": "abc", "another signer": token(other, "bob"),
                   "unknown key ID": token(good, "bob", kid="nope"), "alg none": token(good, "bob", alg="none"),
                   "alg HS256 with the public key": token(good, "bob", alg="HS256"),
                   "expired": token(good, "bob", iat=now - 7200, exp=now - 3600),
                   "another project": token(good, "bob", aud="other"), "another issuer": token(good, "bob", iss="https://evil.test"),
                   "account ID with a slash": token(good, "x/periods/y"), "empty account ID": token(good, "")}
        print("sign-in is required on every account route")
        for why, bearer in refused.items():
            got = [call(m, p, bearer, b)[0] for m, p, b in routes]
            check(why, got == [401] * len(routes), got)
        got = [call("POST", "/api/" + p, None, {"args": [{"body": "{}", "headers": {}, "method": "", "path": "", "query": {}}]})[0]
               for p in ["checkout_handler/handleCreateCheckout", "portal_handler/handleCreatePortal", "caller/ownedId"]]
        check("automatic /api/ addresses refuse a made-up request", all(s >= 400 for s in got), got)
        check("refused requests changed nothing", not docs and not stripe_calls, (docs, stripe_calls))

        print("the account is the token's, whatever the request says")
        claims = {"principalId": "bob", "email": "bob@example.com", "uid": "bob", "args": ["bob", "bob@example.com"]}
        s, r = call("POST", "/billing/checkout-session", bob, {"priceId": "price_1", **urls})
        check("bob subscribes", s == 200 and "cus_bob" in r, (s, r))
        s, r = call("POST", "/billing/portal-session", alice, {"returnUrl": "https://site.test/", **claims})
        check("alice naming bob does not open bob's portal", s == 404 and "cus_bob" not in r, (s, r))
        s, r = call("POST", "/billing/checkout-session", alice, {"priceId": "price_1", **urls, **claims})
        check("alice naming bob checks out as alice", s == 200 and "cus_alice" in r and "bob" not in r, (s, r))
        docs["usage/bob/periods/2026_12"] = {"requests": {"integerValue": "77"}}
        s, r = call("GET", "/billing/me/entitlements?period=2026_12&principalId=bob&args=bob&args=2026_12", alice)
        check("alice naming bob reads her own usage", s == 200 and json.loads(r)["monthlyRequestsUsed"] == "0", (s, r))
        s, r = call("GET", "/billing/me/entitlements?period=2026-12", bob)
        check("bob reads his own usage", s == 200 and json.loads(r)["monthlyRequestsUsed"] == "77", (s, r))
        s, r = call("GET", "/billing/me/entitlements?period=" + urllib.parse.quote("../../bob/periods/2026_12", safe=""), alice)
        check("a period that is a path is refused", s == 400, (s, r))

        print("proposals belong to one caller")
        s, r = call("POST", "/billing/proposals", bob, {"targetPlan": "pro_monthly", "requestId": "p1"})
        bobs = json.loads(r).get("proposalId", "")
        check("bob creates one", s == 200 and len(bobs) == 64, (s, r))
        before = dict(docs)
        s, r = call("POST", "/billing/proposals", alice, {"targetPlan": "x", "requestId": "p1", "proposalId": bobs, "principalId": "bob"})
        check("alice cannot overwrite it", s == 200 and docs["payment_proposals/" + bobs] == before["payment_proposals/" + bobs], (s, r))
        check("alice cannot read it", call("GET", f"/billing/proposals/{bobs}", alice)[0] == 404)
        check("alice cannot approve it", call("POST", f"/billing/proposals/{bobs}/approval-link", alice, urls)[0] == 404)
        check("hers and a missing one look the same", call("GET", f"/billing/proposals/{bobs}", alice) == call("GET", "/billing/proposals/none", alice))
        s, r = call("GET", f"/billing/proposals/{bobs}", bob)
        check("bob reads it", s == 200 and "pro_monthly" in r, (s, r))
        s, r = call("POST", f"/billing/proposals/{bobs}/approval-link", bob, urls)
        check("bob approves it", s == 200 and "cus_bob" in r, (s, r))

        print("values reach Stripe as values")
        extra = "&customer=cus_bob&subscription_data[trial_period_days]=365"
        for path, body, name in [("checkout-session", {"priceId": "price_1" + extra, "successUrl": "https://site.test/?a=1" + extra, "cancelUrl": "https://site.test/" + extra}, "success_url"),
                                 ("portal-session", {"returnUrl": "https://site.test/?a=1" + extra}, "return_url")]:
            stripe_calls.clear()
            call("POST", "/billing/" + path, alice, body)
            form = stripe_calls[-1][1] if stripe_calls else {}
            check(path, form.get("customer") == ["cus_alice"] and form.get(name) == ["https://site.test/?a=1" + extra]
                  and "subscription_data[trial_period_days]" not in form, form)

        print("bad input and the webhook")
        check("invalid JSON", call("POST", "/billing/portal-session", alice, "{")[0] == 400)
        check("missing price", call("POST", "/billing/checkout-session", alice, urls)[0] == 400)
        s, r = call("POST", "/billing/webhooks/stripe", None, '{"id":"evt_1"}')
        check("unsigned webhook is refused", s >= 400 or "Missing Stripe-Signature" in r, (s, r))
        event = json.dumps({"id": "evt_1", "type": "unknown.event", "data": {"object": {}}})
        stamp = str(int(time.time()))
        def hook(secret):
            sig = hmac.new(secret, f"{stamp}.{event}".encode(), hashlib.sha256).hexdigest()
            req = urllib.request.Request(f"http://127.0.0.1:{port}/billing/webhooks/stripe", event.encode(), {"Stripe-Signature": f"t={stamp},v1={sig}"})
            try:
                with urllib.request.urlopen(req, timeout=10) as r: return r.status, r.read().decode()
            except urllib.error.HTTPError as e: return e.code, e.read().decode()
        check("wrongly signed webhook is refused", "ignored" not in hook(b"wrong")[1], hook(b"wrong"))
        check("signed webhook still works", "ignored" in hook(b"whsec_local")[1], hook(b"whsec_local"))
        check("the log holds no token", alice not in (folder / "server.log").read_text())
        if failed: print((folder / "server.log").read_text()[-2500:])
    finally:
        if server: server.terminate(); server.wait(10)
        shutil.rmtree(folder, ignore_errors=True)
    print(f"\n{failed} failed" if failed else "\nall passed")
    sys.exit(1 if failed else 0)


main()
