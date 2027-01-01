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
CATALOG = [{"key": k, "name": k, "monthlyRequestLimit": n, "monthlyUnitLimit": n, "maxFileSizeMb": 10, "maxConcurrentJobs": 1, "apiAccess": True}
           for k, n in [("free", 1), ("pro_monthly", 2), ("business_monthly", 3)]]
docs, stripe_calls, certs = {}, [], {}
broken = set()  # collections whose writes fail
unreadable = {}  # collection: status its reads fail with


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
        if name.split("/")[0] in unreadable: return self.reply(unreadable[name.split("/")[0]], {"error": "Document not found: no access"})
        if name in docs: return self.reply(200, {"fields": docs[name]})
        self.reply(404, {"error": "missing"})

    def do_PATCH(self):
        if self.path.split("/documents/")[-1].split("/")[0] in broken:
            self.body()
            return self.reply(500, {"error": "broken"})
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
               "STRIPE_SECRET_KEY": "sk_test_local", "STRIPE_WEBHOOK_SECRET": "whsec_local", "BILLING_PLAN_CATALOG": json.dumps(CATALOG),
               "STRIPE_PRICE_MAP": "price_1=pro_monthly,price_new=business_monthly,price_old=business_monthly",
               "BILLING_CORS_ORIGINS": "https://site.test https://two.test", "AILANG_NO_TRACE": "1"}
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

        def fresh(request_id, plan="pro_monthly"):
            return json.loads(call("POST", "/billing/proposals", bob, {"targetPlan": plan, "requestId": request_id})[1])["proposalId"]

        print("values reach Stripe as values")
        extra = "&customer=cus_bob&subscription_data[trial_period_days]=365"
        for path, body, name in [("checkout-session", {"priceId": "price_1", "successUrl": "https://site.test/?a=1" + extra, "cancelUrl": "https://site.test/" + extra}, "success_url"),
                                 ("portal-session", {"returnUrl": "https://site.test/?a=1" + extra}, "return_url")]:
            stripe_calls.clear()
            call("POST", "/billing/" + path, alice, body)
            form = stripe_calls[-1][1] if stripe_calls else {}
            check(path, form.get("customer") == ["cus_alice"] and form.get(name) == ["https://site.test/?a=1" + extra]
                  and "subscription_data[trial_period_days]" not in form, form)

        print("return addresses stay on our sites")
        bad_urls = ["https://evil.test/", "https://site.test.evil.test/", "https://site.test@evil.test/", "http://site.test/", "//evil.test/",
                    "https://site.test:444/", "https://site.testevil/", "javascript:alert(1)", " https://site.test/", "https://evil.test/https://site.test/",
                    "https://site.test\\@evil.test/", "*"]
        stripe_calls.clear()
        for name, path, body in [("successUrl", "checkout-session", {"priceId": "price_1", **urls}), ("cancelUrl", "checkout-session", {"priceId": "price_1", **urls}),
                                 ("returnUrl", "portal-session", {}), ("successUrl", f"proposals/{fresh('u1')}/approval-link", urls), ("cancelUrl", f"proposals/{fresh('u2')}/approval-link", urls)]:
            got = [call("POST", "/billing/" + path, bob, {**body, name: u})[0] for u in bad_urls]
            check(f"{path.split('/')[0]} {name}", got == [400] * len(bad_urls), got)
        check("nothing reached Stripe", not stripe_calls, stripe_calls)
        got = [call("POST", "/billing/portal-session", bob, {"returnUrl": u})[0] for u in ["https://site.test", "https://site.test/a", "https://two.test/?b=1"]]
        check("both our sites are accepted", got == [200] * 3, got)
        check("checkout without a cancel address", call("POST", "/billing/checkout-session", bob, {"priceId": "price_1", "successUrl": urls["successUrl"]})[0] == 200)

        print("only advertised prices are sold")
        config = json.loads(call("GET", "/billing/config")[1])
        advertised = (json.loads(config["result"]) if "result" in config else config)["prices"]
        check("config advertises the first price of each plan", advertised == {"pro_monthly": "price_1", "business_monthly": "price_new"}, advertised)
        got = [call("POST", "/billing/checkout-session", bob, {"priceId": p, **urls})[0] for p in advertised.values()]
        check("those can be bought", got == [200, 200], got)
        stripe_calls.clear()
        got = [call("POST", "/billing/checkout-session", bob, {"priceId": p, **urls})[0] for p in ["price_old", "price_private", "pro_monthly", "price_1,", "price_1=pro_monthly", "=", " price_1"]]
        check("an old, private or malformed price is refused", got == [400] * 7, got)
        got = [call("POST", f"/billing/proposals/{fresh('x' + p, p)}/approval-link", bob, urls)[0] for p in ["price_old", "price_private", "price_1", "nope"]]
        check("a proposal cannot name a price as its plan", got == [400] * 4, got)
        check("nothing reached Stripe", not stripe_calls, stripe_calls)

        print("bad input and the webhook")
        check("invalid JSON", call("POST", "/billing/portal-session", alice, "{")[0] == 400)
        check("missing price", call("POST", "/billing/checkout-session", alice, urls)[0] == 400)
        s, r = call("POST", "/billing/webhooks/stripe", None, '{"id":"evt_1"}')
        check("unsigned webhook is refused", s >= 400 or "Missing Stripe-Signature" in r, (s, r))
        def hook(event, secret=b"whsec_local", age=0, stamp=None, header="Stripe-Signature"):
            event, stamp = json.dumps(event), str(int(time.time()) - age) if stamp is None else stamp
            sig = hmac.new(secret, f"{stamp}.{event}".encode(), hashlib.sha256).hexdigest()
            with socket.create_connection(("127.0.0.1", port), 10) as c:  # raw, so the header name keeps its case
                c.sendall((f"POST /billing/webhooks/stripe HTTP/1.1\r\nHost: x\r\nConnection: close\r\nContent-Length: {len(event)}\r\n"
                           f"{header}: t={stamp},v1={sig}\r\n\r\n{event}").encode())
                r = b"".join(iter(lambda: c.recv(65536), b"")).decode()
            return int(r.split()[1]), r.split("\r\n\r\n", 1)[1]
        def sub(n, kind="customer.subscription.updated", price="price_1", who="carol"):
            return {"id": f"evt_{n}", "type": kind, "data": {"object": {"id": "sub_1", "status": "active", "metadata": {"principalId": who},
                    "items": {"data": [{"price": {"id": price}}]}}}}
        unknown = {"id": "evt_1", "type": "unknown.event", "data": {"object": {}}}
        s, r = hook(unknown, b"wrong")
        check("wrongly signed webhook is refused", s >= 400 and "ignored" not in r, (s, r))
        s, r = hook(unknown)
        check("signed webhook still works", s == 200 and "ignored" in r, (s, r))
        before = dict(docs)
        got = [hook(sub("old"), **k)[0] for k in [{"age": 301}, {"age": 86400}, {"age": -400}, {"stamp": "soon"}, {"stamp": ""}, {"stamp": "-1"}]]
        check("an old, future or undated webhook is refused", all(x >= 400 for x in got) and docs == before, got)
        s, r = hook(sub("late"), age=240)
        check("a webhook four minutes late is accepted", s == 200 and "processed" in r, (s, r))
        got = [hook(sub("case" + h), header=h)[0] for h in ["stripe-signature", "STRIPE-SIGNATURE"]]
        check("the header name can be in any case", got == [200, 200], got)
        broken.add("billing_events")
        s, r = hook(sub("unsaved"))
        check("an event that cannot be recorded is reported as failed", s >= 400, (s, r))
        broken.clear()
        s, r = hook(sub("unsaved"))
        check("and succeeds when Stripe sends it again", s == 200 and "processed" in r and "already" not in r, (s, r))
        s, r = hook(sub("unsaved"))
        check("a repeat is not applied twice", s == 200 and "already_processed" in r, (s, r))
        plan = lambda who: docs.get("entitlements/" + who, {}).get("plan", {}).get("stringValue")
        hook(sub("legacy", price="price_old", who="dave"))
        check("a subscriber on an old price keeps the plan", plan("dave") == "business_monthly", plan("dave"))
        hook(sub("s1", "customer.subscription.created", who="erin"))
        first = plan("erin")
        hook({"id": "evt_s2", "type": "checkout.session.completed", "data": {"object": {"id": "cs_1", "subscription": "sub_1", "metadata": {"principalId": "erin"}}}})
        check("finishing checkout does not reset the plan", first == plan("erin") == "pro_monthly", (first, plan("erin")))
        ending = sub("s2b", who="erin")
        ending["data"]["object"].update(cancel_at_period_end=True, current_period_end=1702592000)
        hook(ending)
        saved = docs["subscriptions/erin"]
        check("a pending cancellation is saved and the plan stays", plan("erin") == "pro_monthly" and saved["cancelAtPeriodEnd"] == {"booleanValue": True}
              and saved["currentPeriodEnd"] == {"stringValue": "1702592000"}, saved)
        gone = sub("s3", "customer.subscription.deleted", who="erin")
        gone["data"]["object"]["status"] = "canceled"
        hook(gone)
        check("cancelling ends the plan", plan("erin") == "free", plan("erin"))

        print("a record that cannot be read is not a missing one")
        mine = json.loads(call("POST", "/billing/proposals", bob, {"targetPlan": "pro_monthly", "requestId": "r1"})[1])["proposalId"]
        reads = [("entitlements", "GET", "/billing/me/entitlements?period=2026_12", None), ("usage", "GET", "/billing/me/entitlements?period=2026_12", None),
                 ("billing_customers", "POST", "/billing/checkout-session", {"priceId": "price_1", **urls}),
                 ("billing_customers", "POST", "/billing/portal-session", {"returnUrl": "https://site.test/"}),
                 ("billing_customers", "POST", f"/billing/proposals/{mine}/approval-link", urls),
                 ("payment_proposals", "GET", f"/billing/proposals/{mine}", None), ("payment_proposals", "POST", f"/billing/proposals/{mine}/approval-link", urls)]
        before = dict(docs)
        stripe_calls.clear()
        for name, method, path, body in reads:
            got = []
            for status in [403, 500]:
                unreadable[name] = status
                got.append(call(method, path, bob, body))
                unreadable.clear()
            check(f"{name}: {path.split('?')[0].replace(mine, 'id')} answers 502", all(s == 502 and "no access" not in r for s, r in got), got)
        check("no second customer, and nothing changed", not stripe_calls and docs == before, stripe_calls)
        got = [call(m, p, bob, b)[0] for _, m, p, b in reads]
        check("they work again afterwards", got == [200] * 6 + [409], got)  # 409: approved two calls earlier
        again = sub("s1", "customer.subscription.created", who="erin")
        unreadable["billing_events"] = 500
        s, r = hook(again)
        check("a repeat webhook is not applied while past events are unreadable", s >= 400 and plan("erin") == "free", (s, r, plan("erin")))
        unreadable.clear()
        s, r = hook(again)
        check("and is recognised as a repeat afterwards", s == 200 and "already_processed" in r and plan("erin") == "free", (s, r))
        broken.add("billing_customers")
        stripe_calls.clear()
        s, r = call("POST", "/billing/checkout-session", token(good, "frank"), {"priceId": "price_1", **urls})
        check("checkout stops if the new customer cannot be saved", s == 502 and len(stripe_calls) == 1, (s, r, stripe_calls))
        broken.clear()
        check("the log holds no token", alice not in (folder / "server.log").read_text())
        if failed: print((folder / "server.log").read_text()[-2500:])
    finally:
        if server: server.terminate(); server.wait(10)
        shutil.rmtree(folder, ignore_errors=True)
    print(f"\n{failed} failed" if failed else "\nall passed")
    sys.exit(1 if failed else 0)


main()
