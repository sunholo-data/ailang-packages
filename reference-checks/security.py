"""secretbox, jwt_sign, s3_sigv4 against Wycheproof, the AWS suite, cryptography, PyJWT and botocore."""
import base64, datetime, hashlib, hmac, json, random, sys, warnings
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, unquote
from unittest import mock
import botocore.auth, botocore.awsrequest, botocore.credentials
import jwt
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from refcheck import CACHE, Report, run_driver

warnings.filterwarnings("ignore")
R = random.Random(20261228)
rb = lambda n: R.getrandbits(8 * n).to_bytes(n, "big") if n else b""
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
unb64 = lambda s: base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
wp = lambda n: json.loads((CACHE / "wycheproof" / f"{n}.json").read_text())["testGroups"]


def secretbox(rep):
    cases, judge = [], []
    def case(check, name, c, want):  # want: hex string, True (any ok) or None (must refuse)
        cases.append(c); judge.append((check, name, want))
    for g in wp("aes_gcm_test"):
        for t in g["tests"]:
            c = dict(key=t["key"], iv=t["iv"], aad=t["aad"], msg=t["msg"], ct=t["ct"] + t["tag"])
            fits = g["keySize"] == 256 and g["ivSize"] == 96 and g["tagSize"] == 128
            valid = t["result"] == "valid"
            name = f"tc{t['tcId']} {t['comment']}"
            if fits:
                case("secretbox open: Wycheproof AES-256-GCM", name, {"op": "box_open", **c}, t["msg"] if valid else None)
                if valid: case("secretbox seal: Wycheproof AES-256-GCM", name, {"op": "box_seal", **c}, c["ct"])
            else:
                case("secretbox refuses other key/nonce sizes", name, {"op": "box_open", **c}, None)
            if g["ivSize"] == 96 and g["tagSize"] == 128:
                case("std/crypto AES-GCM: Wycheproof", name, {"op": "std_gcm_open", **c}, t["msg"] if valid else None)
    for g in wp("hkdf_sha256_test"):
        for t in g["tests"]:
            case("secretbox HKDF: Wycheproof", f"tc{t['tcId']}", dict(op="box_hkdf", ikm=t["ikm"], salt=t["salt"], info=t["info"], size=t["size"]),
                 t["okm"] if t["result"] == "valid" else None)
    for g in wp("pbkdf2_hmacsha256_test"):
        for t in g["tests"]:
            c = dict(password=t["password"], salt=t["salt"], iter=t["iterationCount"], size=t["dkLen"])
            case("std/crypto PBKDF2: Wycheproof", f"tc{t['tcId']}", {"op": "std_pbkdf2", **c}, t["dk"])
            if t["iterationCount"] < 100000:
                case("secretbox PBKDF2 refuses low iteration counts", f"tc{t['tcId']}", {"op": "box_pbkdf2", **c}, None)
    for i, (pw, salt, it, n) in enumerate([(b"pw", rb(8), 100000, 32), ("pässwörd".encode(), rb(16), 100001, 16), (b"", rb(16), 100000, 64), (rb(200), rb(64), 120000, 100)]):
        case("secretbox PBKDF2: Python hashlib", f"#{i}", dict(op="box_pbkdf2", password=pw.hex(), salt=salt.hex(), iter=it, size=n),
             hashlib.pbkdf2_hmac("sha256", pw, salt, it, n).hex())
    ours = []
    for i in range(60):
        k, iv, m, a = rb(32), rb(12), rb(R.choice([0, 1, 15, 16, 17, 100, 3000])), rb(R.choice([0, 1, 20]))
        ct = AESGCM(k).encrypt(iv, m, a)
        c = dict(key=k.hex(), aad=a.hex())
        wire = f"sbx1.{b64(iv)}.{b64(ct)}"
        case("box made by cryptography opens here", f"#{i}", dict(op="box_wire_open", wire=wire, **c), m.hex())
        case("hex box made by cryptography opens here", f"#{i}", dict(op="box_hex_open", wire=(b"\1" + iv + ct).hex(), **c), m.hex())
        ours.append((len(cases), k, a, m))
        case("box made here opens in cryptography", f"#{i}", dict(op="box_wire", iv=iv.hex(), msg=m.hex(), **c), True)
        flip = lambda b: (lambda j: b[:j] + bytes([b[j] ^ (1 << R.randrange(8))]) + b[j + 1:])(R.randrange(len(b)))
        w = lambda n, x: f"sbx1.{b64(n)}.{b64(x)}"
        for label, wr, key, aad in [
            ("one ciphertext/tag bit flipped", w(iv, flip(ct)), k, a), ("one nonce bit flipped", w(flip(iv), ct), k, a),
            ("one key bit flipped", wire, flip(k), a), ("aad extended", wire, k, a + b"\0"),
            ("last byte cut", w(iv, ct[:-1]), k, a), ("tag cut", w(iv, ct[:-16]), k, a), ("byte appended", w(iv, ct + b"\0"), k, a),
            ("nonce of 11 bytes", w(iv[:11], ct), k, a), ("nonce of 13 bytes", w(iv + b"\0", ct), k, a), ("key of 31 bytes", wire, k[:31], a),
            ("key of 16 bytes", wire, k[:16], a), ("version sbx2", "sbx2" + wire[4:], k, a), ("version missing", wire[5:], k, a),
            ("padding added", wire + "=", k, a), ("newline added", wire + "\n", k, a), ("space added", " " + wire, k, a),
            ("extra segment", wire + ".AA", k, a), ("empty string", "", k, a)]:
            case("tampered or malformed box refused", f"#{i} {label}", dict(op="box_wire_open", wire=wr, key=key.hex(), aad=aad.hex()), None)
        case("tampered or malformed box refused", f"#{i} hex version 2", dict(op="box_hex_open", wire=(b"\2" + iv + ct).hex(), **c), None)
        case("tampered or malformed box refused", f"#{i} hex 28 bytes", dict(op="box_hex_open", wire=(b"\1" + iv + ct).hex()[:56], **c), None)
    k, iv = rb(32), rb(12)
    for raw in (b"\xff\xfe", b"ok\x80", b"\xed\xa0\x80"):
        case("openString on bytes that are not UTF-8: refused", raw.hex(), dict(op="box_open_string", key=k.hex(), iv=iv.hex(), ct=AESGCM(k).encrypt(iv, raw, b"").hex()), None)
    out = run_driver("security", cases)
    for (check, name, want), got in zip(judge, out):
        ok = "ok" in got if want is True else "err" in got if want is None else got.get("ok") == want
        rep.add(check, name, ok, got, "refusal" if want is None else want)
    for i, k, a, m in ours:
        _, n, ct = out[i]["ok"].split(".")
        rep.add("box made here opens in cryptography", f"case {i}: decrypt", AESGCM(k).decrypt(unb64(n), unb64(ct), a) == m)


def jwt_sign(rep):
    cases, judge = [], []
    def case(check, name, c, want):
        cases.append(c); judge.append((check, name, want))
    for f, op in (("hmac_sha256_test", "std_hmac256"), ("hmac_sha512_test", "std_hmac512")):
        for g in wp(f):
            for t in g["tests"]:
                case(f"std/crypto {f[:-5]}: Wycheproof", f"tc{t['tcId']}", dict(op=op, key=t["key"], msg=t["msg"]), ("tag", t["tag"], t["result"] == "valid"))
    for g in wp("ed25519_test"):
        for t in g["tests"]:
            if t["result"] == "acceptable": continue
            case("std/crypto Ed25519: Wycheproof", f"tc{t['tcId']} {t['comment']}", dict(op="std_ed25519", pk=g["publicKey"]["pk"], msg=t["msg"], sig=t["sig"]), ("is", t["result"] == "valid"))
    # Payloads in these JWS vectors are not claims objects: "signature ok" then shows as a JSON error in the
    # claims. An error about the base64url text of the claims is a refusal of the token's encoding.
    # Two "invalid" vectors (tc367, tc370) are byte-identical to the "valid" tc357, so they are left out.
    for f in ("json_web_signature_test", "json_web_crypto_test"):
        for g in wp(f):
            key = g.get("private", {})
            if key.get("kty") != "oct" or key.get("alg") != "HS256": continue
            valid = {t["jws"] for t in g["tests"] if t["result"] == "valid" and isinstance(t["jws"], str)}
            for t in g["tests"]:
                if not isinstance(t.get("jws"), str): continue
                if t["result"] == "invalid" and t["jws"] in valid: continue
                case(f"jwt_sign HS256: Wycheproof {f[:-5]}", f"tc{t['tcId']} {t['comment']}", dict(op="jwt_256", key=unb64(key["k"]).hex(), jws=t["jws"], now=0), ("sig", t["result"] == "valid"))
    hk, ek = rb(64), Ed25519PrivateKey.from_private_bytes(rb(32))
    seed, pub = ek.private_bytes_raw(), ek.public_key().public_bytes_raw()
    algs = {"256": ("HS256", hk, hk, hk), "512": ("HS512", hk, hk, hk), "ed": ("EdDSA", seed + pub, pub, ek)}
    def sign(alg, data):
        if alg == "EdDSA": return ek.sign(data)
        return hmac.new(hk, data, hashlib.sha256 if alg == "HS256" else hashlib.sha512).digest()
    def forge(alg, header, payload):  # correctly signed over whatever bytes are given
        h = header if isinstance(header, bytes) else json.dumps(header).encode()
        p = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        s = f"{b64(h)}.{b64(p)}"
        return s, b64(sign(alg, s.encode()))
    made = []
    for op, (alg, sk, vk, pk) in algs.items():
        for i in range(50):
            cl = {"sub": R.choice(["a", "Zoë", "日本", "😀", 'q"\\\n', ""]), "n": R.randrange(-2**53, 2**53), "f": R.choice([0.1, 1e-7, 1e21, -2.5]),
                  "list": [1, None, True, {"x": []}], "exp": 4000000000}
            case(f"{alg} token made by PyJWT verifies here", f"#{i}", dict(op="jwt_" + op, key=vk.hex(), jws=jwt.encode(cl, pk, alg), now=1), ("claims", cl))
            made.append((len(cases), alg, pk, cl))
            case(f"{alg} token made here verifies in PyJWT", f"#{i}", dict(op="jwt_sign_" + op, key=sk.hex(), claims=cl), ("any",))
        H, C = {"alg": alg, "typ": "JWT"}, {"sub": "x", "exp": 2000}
        inp, sg = forge(alg, H, C)
        good = f"{inp}.{sg}"
        hd, pl = inp.split(".")
        def att(name, tok, accept=False, now=1000, key=vk):
            case(f"{alg} attack and edge cases", name, dict(op="jwt_" + op, key=key.hex(), jws=tok, now=now), ("accept", accept))
        ok = lambda h, p: ".".join(forge(alg, h, p))
        att("untouched token", good, True)
        for a in ("none", "None", "NONE", "nOnE", ""):
            for tail in ("", sg): att(f"alg {a!r} sig {'kept' if tail else 'empty'}", f"{b64(json.dumps({'alg': a}).encode())}.{pl}.{tail}")
        for a in ("none", alg.lower(), alg + " ", "RS256", "ES256", "HS384", "Ed25519"): att(f"validly signed but alg {a!r}", ok({"alg": a}, C))
        for a in ("HS256", "HS512", "EdDSA"):
            if a != alg: att(f"signed as {alg} but header says {a}", ok({"alg": a}, C))
        if alg == "EdDSA":
            for a, fn in (("HS256", hashlib.sha256), ("HS512", hashlib.sha512), ("EdDSA", hashlib.sha512)):
                s = f"{b64(json.dumps({'alg': a}).encode())}.{pl}"
                att(f"HMAC keyed with the public key, alg {a}", s + "." + b64(hmac.new(pub, s.encode(), fn).digest()))
        att("alg missing", ok({"typ": "JWT"}, C)); att("alg is a list", ok({"alg": [alg]}, C)); att("alg is null", ok({"alg": None}, C))
        att("duplicate alg", ok(f'{{"alg":"none","alg":"{alg}"}}'.encode(), C))
        att("duplicate claim", ok(H, b'{"sub":"a","sub":"b"}')); att("duplicate nested claim", ok(H, b'{"o":{"a":1,"a":2}}'))
        att("duplicate claim via escape", ok(H, b'{"sub":"a","s\\u0075b":"b"}'))
        att("crit header", ok({**H, "crit": ["exp"], "exp": 1}, C)); att("crit empty", ok({**H, "crit": []}, C))
        att("header is an array", ok(b'["alg"]', C)); att("claims are an array", ok(H, b"[1]")); att("claims are a string", ok(H, b'"x"')); att("claims are null", ok(H, b"null"))
        att("trailing data in claims", ok(H, b'{"sub":"a"}{}')); att("trailing comma", ok(H, b'{"sub":"a",}')); att("comment in claims", ok(H, b'{"sub":"a"/**/}'))
        att("claims not UTF-8", ok(H, b'{"sub":"\xff"}')); att("header not UTF-8", ok(f'{{"alg":"{alg}","k":"\xff"}}'.encode("latin1"), C))
        att("lone surrogate escape", ok(H, b'{"sub":"\\ud800"}'), None); att("BOM before claims", ok(H, b'\xef\xbb\xbf{"sub":"a"}'))
        att("NaN claim", ok(H, b'{"exp":NaN}')); att("Infinity claim", ok(H, b'{"exp":Infinity}'))
        for nm, t in {"padding on signature": good + "=", "newline at end": good + "\n", "space at start": " " + good, "two segments": inp, "four segments": good + ".x",
                      "empty signature": inp + ".", "empty claims": f"{hd}..{sg}", "empty header": f".{pl}.{sg}", "empty": "", "dots": "..", "signature cut": f"{inp}.{b64(unb64(sg)[:-1])}",
                      "signature extended": f"{inp}.{b64(unb64(sg) + bytes(1))}", "signature zero": f"{inp}.{b64(bytes(len(unb64(sg))))}", "claims swapped": f"{hd}.{b64(b'{}')}.{sg}",
                      "Bearer prefix": "Bearer " + good}.items(): att(nm, t)
        last = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
        if len(unb64(sg)) % 3: att("signature with stray low bits", good[:-1] + last[last.index(good[-1]) + 1])
        for i in range(12):
            j = R.randrange(len(unb64(sg))); s = bytearray(unb64(sg)); s[j] ^= 1 << R.randrange(8); att(f"signature bit flip {i}", f"{inp}.{b64(bytes(s))}")
        for nm, cl, now, acc in [
            ("now = exp", b'{"exp":2000}', 2000, False), ("now = exp-1", b'{"exp":2000}', 1999, True), ("now = nbf", b'{"nbf":2000}', 2000, True), ("now = nbf-1", b'{"nbf":2000}', 1999, False),
            ("exp 2000.5 at 2000", b'{"exp":2000.5}', 2000, True), ("exp 2000.5 at 2001", b'{"exp":2000.5}', 2001, False), ("exp 2e3 at 2000", b'{"exp":2e3}', 2000, False),
            ("exp string", b'{"exp":"9999"}', 1, False), ("exp null", b'{"exp":null}', 1, False), ("exp true", b'{"exp":true}', 1, False), ("exp list", b'{"exp":[9999]}', 1, False),
            ("exp negative", b'{"exp":-1}', 1, False), ("exp 0", b'{"exp":0}', 1, False), ("exp above int64", b'{"exp":99999999999999999999}', 1, True),
            ("exp below int64", b'{"exp":-99999999999999999999}', 1, False), ("nbf above int64", b'{"nbf":99999999999999999999}', 1, False), ("nbf 1e300", b'{"nbf":1e300}', 1, False),
            ("exp -1e300", b'{"exp":-1e300}', 1, False), ("exp 1e999", b'{"exp":1e999}', 1, None), ("exp -1e999", b'{"exp":-1e999}', 1, False), ("nbf 1e999", b'{"nbf":1e999}', 1, False),
            ("nbf string", b'{"nbf":"1"}', 5, False), ("iat string", b'{"iat":"1"}', 5, False), ("no time claims", b'{}', 5, True)]: att("claims: " + nm, ok(H, cl), acc, now)
        att("empty key", good, key=b"")
        if alg != "EdDSA":
            z = f"{hd}.{pl}"
            att("token signed with the empty key", z + "." + b64(hmac.new(b"", z.encode(), hashlib.sha256 if alg == "HS256" else hashlib.sha512).digest()), key=b"")
    out = run_driver("security", cases)
    for (check, name, w), got in zip(judge, out):
        if w[0] == "tag": good = (got["ok"][:len(w[1])] == w[1]) == w[2]
        elif w[0] == "is": good = got["ok"] is w[1]
        elif w[0] == "sig": good = ("ok" in got or got["err"].startswith("invalid JWT claims: invalid claims JSON")) == w[1]
        elif w[0] == "claims": good = "ok" in got and json.loads(got["ok"]) == w[1]
        elif w[0] == "accept": good = w[1] is None or ("ok" in got) == w[1]
        else: good = "ok" in got
        if w == ("accept", None): print("   note:", check, name, "->", got)
        rep.add(check, name, good, got, w)
    for i, alg, pk, cl in made:
        k = pk if alg != "EdDSA" else pk.public_key()
        rep.add(f"{alg} token made here verifies in PyJWT", f"case {i}: decode", jwt.decode(out[i]["ok"], k, [alg]) == cl)


def aws_suite(rep):
    """AWS's published SigV4 suite (Apache-2.0, as kept in botocore), through the exported building blocks."""
    root, cases, judge = CACHE / "botocore/tests/unit/auth/aws4_testsuite", [], []
    for f in sorted(root.rglob("*.req")):
        read = lambda ext: f.with_suffix(ext).read_text().replace("\r\n", "\n")
        head, _, body = read(".req").partition("\n\n")
        first, *lines = head.split("\n")
        method, target = first.split(" ", 1)[0], first.split(" ", 1)[1].rsplit(" ", 1)[0]
        path, _, q = target.partition("?")
        headers = []
        for l in lines:
            if l[:1] in " \t": headers[-1]["value"] += "\n" + l
            else: headers.append(dict(zip(("name", "value"), l.split(":", 1))))
        tok = [l for l in read(".creq").split("\n") if l.startswith("x-amz-security-token:")]
        if tok and not any(h["name"].lower() == "x-amz-security-token" for h in headers):
            headers.append(dict(name="X-Amz-Security-Token", value=tok[0].split(":", 1)[1]))
        query = [dict(name=unquote(k), value=unquote(v)) for k, _, v in (p.partition("=") for p in q.split("&"))] if q else []
        cases.append(dict(op="s3_parts", method=method, path=path, query=query, headers=headers, payloadHash=hashlib.sha256(body.encode()).hexdigest(),
                          secret="wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY", region="us-east-1", service="service", date="20150830T123600Z"))
        judge.append((str(f.parent.relative_to(root)), read(".creq"), read(".sts"), read(".authz").rsplit("Signature=", 1)[1].strip()))
    for (name, creq, sts, sig), got in zip(judge, run_driver("security", cases)):
        group = "AWS suite, path normalisation (S3 does not normalise)" if name.startswith("normalize") else "AWS suite"
        rep.add(f"{group}: canonical request", name, got["creq"] == creq, got["creq"], creq)
        rep.add(f"{group}: string to sign and signature", name, (got["sts"], got["ok"]) == (sts, sig), got["ok"], sig)


def s3(rep):
    aws_suite(rep)
    cases, judge = [], []
    def case(check, name, c, want):
        cases.append(c); judge.append((check, name, want))
    now = datetime.datetime(2026, 12, 28, 20, 0, 0, tzinfo=datetime.timezone.utc)
    chars = ["a", "Z", "0", "-", "_", ".", "~", " ", "+", "%", "&", "=", "?", "#", "/", "é", "日", "😀", "*", "'", "(", ")", "!", "$", ",", ":", ";", "@", '"', "\\", "|", "<"]
    word = lambda lo, hi: "".join(R.choice(chars) for _ in range(R.randint(lo, hi)))
    enc = lambda s, safe="": quote(s, safe=safe + "-_.~")
    for i in range(150):
        host, path = "bucket.s3.eu-west-1.amazonaws.com", "/" + word(0, 14)
        q = {word(1, 5): word(0, 6) for _ in range(R.randint(0, 4))}
        hd = {f"x-amz-meta-{R.choice('abcdef')}{j}": R.choice(["v", "  two  spaces ", "Mixed Case", "a,b", "tab\tin", "x=1;y"]) for j in range(R.randint(0, 3))}
        token = R.choice([None, "FwoG/token+==", "simple"]); method = R.choice(["GET", "PUT", "DELETE", "HEAD", "POST"])
        cr = botocore.credentials.Credentials("AKIDEXAMPLE", "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY", token)
        url = f"https://{host}{enc(path, '/')}" + ("?" + "&".join(f"{enc(k)}={enc(v)}" for k, v in q.items()) if q else "")
        base = dict(akid=cr.access_key, secret=cr.secret_key, method=method, host=host, path=path, query=[dict(name=k, value=v) for k, v in q.items()],
                    headers=[dict(name=k, value=v) for k, v in hd.items()], region="eu-west-1", service="s3", date="20261228T200000Z", expires=900)
        if token: base["token"] = token
        body = R.choice([b"", b"hello"])
        with mock.patch.object(botocore.auth, "get_current_datetime", lambda *a, **k: now):
            r = botocore.awsrequest.AWSRequest(method=method, url=url, headers=dict(hd), data=body)
            botocore.auth.S3SigV4Auth(cr, "s3", "eu-west-1").add_auth(r)
            case("signRequest: botocore S3SigV4Auth", f"#{i} {method} {path} {q} {hd}", {"op": "s3_sign", **base, "payloadHash": hashlib.sha256(body).hexdigest()}, r.headers["Authorization"])
            r = botocore.awsrequest.AWSRequest(method=method, url=url, headers=dict(hd))
            botocore.auth.S3SigV4QueryAuth(cr, "s3", "eu-west-1", expires=900).add_auth(r)
            case("presignUrl: botocore S3SigV4QueryAuth", f"#{i} {method} {path} {q} {hd}", {"op": "s3_presign", **base, "payloadHash": ""}, r.url.rsplit("=", 1)[1])
    out = run_driver("security", cases)
    for (check, name, want), got in zip(judge, out):
        rep.add(check, name, (got.get("auth") if "Auth" in want or want.startswith("AWS4") else got["ok"]) == want, got, want)


if __name__ == "__main__":
    def one(f):
        r = Report(f.__name__); f(r); return r
    with ThreadPoolExecutor() as ex:
        for r in ex.map(one, (secretbox, jwt_sign, s3)): print("==", r.name); r.finish()
