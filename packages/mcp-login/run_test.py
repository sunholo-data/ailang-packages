"""Signs in to a strict fake service on this machine. No real service is called, and no browser is opened.

    uvx pytest run_test.py
"""
import json
import os
import pathlib
import re
import stat
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse as up
import urllib.request

import pytest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from test_service import serve  # noqa: E402

# Follows the login as a browser does, and first knocks on the page as a stranger would.
BROWSER = """#!%s
import sys, urllib.request as r, urllib.parse as up
back = up.parse_qs(up.urlsplit(sys.argv[1]).query)["redirect_uri"][0]
for junk in ("?code=evil&state=wrong", "?error=evil", "?code=evil"):
    r.urlopen(back + junk).read()
page = r.urlopen(sys.argv[1])
open(%r, "w").write(page.headers["Content-Type"] + "|" + page.read().decode())
"""


@pytest.fixture
def do(tmp_path):
    browser = tmp_path / "browser"
    browser.write_text(BROWSER % (sys.executable, str(tmp_path / "page")))
    browser.chmod(0o755)

    def go(st, what, text="", seconds=0, **site):
        site = {"dir": str(tmp_path / "logins"), "url": st.url, "name": "Demo", "page": "", "client": "", "secret": "", "port": 0} | site
        args = json.dumps({"what": what, "site": site, "text": text, "seconds": seconds})
        env = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "BROWSER": str(browser), "TMPDIR": str(tmp_path)}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process,Clock,Net,Rand", "--net-allow-http", "--net-allow-localhost", "--process-timeout", "60s", "--no-print", "--entry", "main", "--args-json", args, HERE / "demo.ail"],
                           env=env, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        return p.stdout.splitlines()
    return go


def follow(address):
    """Where a browser on another machine ends up: a page that doesn't load, whose address can be copied."""
    class Stop(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *_):
            return None
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.build_opener(Stop).open(address)
    assert e.value.code == 302, e.value.read()
    return e.value.headers["Location"]


def login(do, st, **site):
    address, more = do(st, "in", **site)
    assert more == "done false"
    return do(st, "finish", follow(address), **site)


def token(do, st, refused=""):
    [out] = do(st, "bearer", refused)
    m = re.fullmatch(r'Some\("?(.*?)"?\)', out)
    return m[1] if m else out


def test_through_the_browser(do, tmp_path):
    st = serve()
    assert token(do, st) == "None"
    address, said = do(st, "in", seconds=20)
    assert said == "done true"
    assert (tmp_path / "page").read_text().startswith("text/plain; charset=utf-8|Thank you.")
    assert st.asked["scope"] == "read offline_access" and token(do, st) in st.access
    [saved] = (tmp_path / "logins").iterdir()  # nothing half done is left
    assert stat.S_IMODE(saved.stat().st_mode) == 0o600
    assert not [p for p in tmp_path.iterdir() if p.name.startswith("tmp.")]
    port = up.urlsplit(st.asked["redirect_uri"]).port
    with pytest.raises(OSError):
        urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2)
    assert do(st, "out") == ["out"] and token(do, st) == "None"


def test_with_a_browser_on_another_machine(do, tmp_path):
    st = serve()
    address, said = do(st, "in")
    assert said == "done false" and token(do, st) == "None"
    [pending] = (tmp_path / "logins").iterdir()
    assert stat.S_IMODE(pending.stat().st_mode) == 0o600
    back = follow(address)
    assert do(st, "finish", "http://127.0.0.1:1/callback?code=x&state=wrong") == ["error: that is not the answer to this login"]
    assert do(st, "finish", f"  {back}\n") == ["done"] and token(do, st) in st.access
    assert do(st, "finish", back) == ["error: no login is under way"]


def test_an_old_login_is_over(do, tmp_path):
    st = serve()
    address = do(st, "in")[0]
    [pending] = (tmp_path / "logins").iterdir()
    d = json.loads(pending.read_text())
    pending.write_text(json.dumps(d | {"at": d["at"] - 901_000}))
    assert "too old" in do(st, "finish", follow(address))[0] and st.access == {}


@pytest.mark.parametrize("odd", [
    {"silent": True},
    {"silent": True, "resource_at": "/.well-known/oauth-protected-resource"},
    {"service_at": "/.well-known/openid-configuration/as"},
    {"service_at": "/as/.well-known/openid-configuration"},
    {"service": {"authorization_response_iss_parameter_supported": None}, "back": {"iss": None}},
    {"gives": {"client_secret": "s+/ :%", "token_endpoint_auth_method": "client_secret_post"}},
    {"gives": {"client_secret": "s+/ %", "token_endpoint_auth_method": "client_secret_basic"}},
], ids=["no header", "at the root", "openid", "openid, old place", "no iss", "secret in the form", "secret in the header"])
def test_other_honest_services(do, odd):
    st = serve(**odd)
    assert login(do, st) == ["done"] and token(do, st) in st.access


def test_an_old_server_that_signs_people_in_itself(do):
    st = serve(silent=True, resource_at="/none", service_at="/.well-known/oauth-authorization-server")
    st.odd |= {"issuer": st.me, "back": {"iss": st.me}}
    assert login(do, st) == ["done"] and token(do, st) in st.access


def test_a_page_about_the_client_or_an_id_of_ones_own(do):
    page = "https://me.example/client.json"
    st = serve(service={"client_id_metadata_document_supported": True}, page=page)
    assert login(do, st, page=page) == ["done"] and st.asked["client_id"] == page and ("POST", "/register") not in st.log
    mine = serve(service={"client_id_metadata_document_supported": True}, page=page)
    mine.clients["me"] = {"redirect_uris": ["http://127.0.0.1:47001/callback"], "client_secret": "s"}
    assert login(do, mine, page=page, client="me", secret="s", port=47001) == ["done"] and ("POST", "/register") not in mine.log


EVIL = "http://evil.example"


@pytest.mark.parametrize("odd, why", [
    ({"open": True}, "doesn't ask for a login"),
    ({"resource": "https://other.example/mcp"}, "login of another server"),
    ({"sends_to": EVIL}, "not safe to sign in at"),
    ({"meta": EVIL}, "not safe to sign in at"),
    ({"issuer": "https://honest.example"}, "someone else"),
    ({"service": {"code_challenge_methods_supported": None}}, "PKCE"),
    ({"service": {"code_challenge_methods_supported": ["plain"]}}, "PKCE"),
    ({"service": {"token_endpoint": EVIL}}, "missing or not safe"),
    ({"service": {"authorization_endpoint": "file:///etc/passwd"}}, "missing or not safe"),
    ({"service": {"registration_endpoint": None}}, "registered by hand"),
    ({"no_register": True}, "invalid_redirect_uri: not here"),
], ids=lambda x: "" if isinstance(x, str) else "-".join(x))
def test_what_it_refuses_to_start(do, tmp_path, odd, why):
    [said] = do(serve(**odd), "in")
    assert said.startswith("error: ") and why in said
    assert not (tmp_path / "logins").exists()


@pytest.mark.parametrize("odd, why", [
    ({"denies": True}, "access_denied: No, thanks"),
    ({"denies": True, "back": {"iss": "https://evil.example"}}, "from someone else"),
    ({"back": {"iss": "https://evil.example"}}, "from someone else"),
    ({"back": {"iss": None}}, "doesn't say who"),
    ({"back": {"state": "x"}}, "not the answer"),
    ({"token": {"token_type": "mac"}}, "kind of token"),
    ({"down": True}, "HTTP 503"),
], ids=["denied", "denied by another", "another", "no iss", "state", "kind", "down"])
def test_what_it_refuses_to_believe(do, odd, why):
    st = serve(**odd)
    [said] = login(do, st)
    assert said.startswith("error: ") and why in said and token(do, st) == "None"
    if "back" in odd:  # the code never left
        assert ("POST", "/token") not in st.log


def test_a_token_is_renewed(do):
    st = serve(lasts=1)
    login(do, st)
    old = next(iter(st.access))
    st.odd["lasts"] = 3600
    new = token(do, st)
    assert new != old and new in st.access and token(do, st) == new
    newer = token(do, st, refused=new)  # the server turned it down, though it looked good
    assert newer != new and token(do, st, refused=new) == newer
    st.odd["down"] = True
    assert "503" in token(do, st, refused=newer)
    st.odd["down"] = False
    assert token(do, st, refused=newer) not in ("None", newer)  # a service that was down doesn't end the login
    st.refresh.clear()
    assert token(do, st, refused=token(do, st)) == "None" and token(do, st) == "None"


def test_many_programs_renew_it_once(do):
    st = serve(lasts=1, slow=0.7)
    login(do, st)
    st.odd["lasts"] = 3600
    got = []
    all_ = [threading.Thread(target=lambda: got.append(token(do, st))) for _ in range(6)]
    [t.start() for t in all_], [t.join() for t in all_]
    assert len(set(got)) == 1 and got[0] in st.access and len(got) == 6


def test_a_lock_left_behind(do, tmp_path):
    st = serve(lasts=1)
    login(do, st)
    [f] = (tmp_path / "logins").iterdir()
    left = pathlib.Path(f"{f}.lock")
    left.mkdir()
    os.utime(left, (time.time() - 90,) * 2)
    st.odd["lasts"] = 3600
    assert token(do, st) in st.access and not left.exists()


def test_without_a_refresh_token_it_just_ends(do):
    st = serve(lasts=1, token={"refresh_token": ""})
    login(do, st)
    assert token(do, st) == "None"


def test_the_page_goes_when_the_program_does(tmp_path):
    st = serve()
    (tmp_path / "browser").write_text("#!/bin/sh\n")
    (tmp_path / "browser").chmod(0o755)
    site = {"dir": str(tmp_path / "logins"), "url": st.url, "name": "Demo", "page": "", "client": "", "secret": "", "port": 47113}
    p = subprocess.Popen(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process,Clock,Net,Rand", "--net-allow-http", "--net-allow-localhost", "--process-timeout", "60s", "--no-print", "--entry", "main", "--args-json", json.dumps({"what": "in", "site": site, "text": "", "seconds": 40}), HERE / "demo.ail"],
                         env={"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "BROWSER": str(tmp_path / "browser"), "TMPDIR": str(tmp_path)}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def there():
        try:
            urllib.request.urlopen("http://127.0.0.1:47113/callback?x=1", timeout=2)
            return True
        except OSError:
            return False

    def until(want):
        for _ in range(100):
            if there() == want:
                return True
            time.sleep(0.1)
    assert until(True)
    p.kill()
    p.wait()
    assert until(False)
