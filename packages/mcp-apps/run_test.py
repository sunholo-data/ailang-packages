"""What an app can and can't do in a real Chrome. The other tests are in harness-tests/mcp_apps.ail. Needs Playwright and Chrome."""
import http.server
import json
import os
import subprocess
import threading
import time
from pathlib import Path

import pytest

HERE = Path(__file__).parent.parent.parent / "harness-tests"
AILANG = os.environ.get("AILANG", "ailang")
URI = "ui://demo/page.html"

# Speaks the protocol by hand, and writes down all it hears.
GOOD = """<!doctype html><html><body><h1>Clock</h1><pre id="log"></pre><script>
let n = 0; const waiting = {};
const ask = (method, params) => new Promise((ok, no) => { n += 1; waiting[n] = [ok, no]; parent.postMessage({jsonrpc: '2.0', id: n, method, params}, '*'); });
const log = (k, v) => { document.getElementById('log').textContent += k + ' ' + JSON.stringify(v) + '\\n'; };
addEventListener('message', e => { const m = e.data; if (m.method) return log(m.method, m.params); const w = waiting[m.id]; if (m.error) w[1](m.error); else w[0](m.result); });
window.go = (method, params) => ask(method, params).then(r => log('ok', r), e => log('no', e));
ask('ui/initialize', {appInfo: {name: 'x', version: '1'}, appCapabilities: {}, protocolVersion: '2026-01-26'}).then(r => {
  log('host', r); parent.postMessage({jsonrpc: '2.0', method: 'ui/notifications/initialized'}, '*'); });
</script></body></html>"""


def facts(html, **more):
    ui = {"csp": more.pop("csp", {})}
    return {"uri": URI, "tool": {"name": "clock", "title": "Clock", "inputSchema": {"type": "object"}}, "arguments": {"zone": "UTC"},
            "result": {"content": [{"type": "text", "text": "noon"}]}, "mayCall": ["clock", "fails"],
            "read": {"contents": [{"uri": URI, "mimeType": "text/html;profile=mcp-app", "text": html, "_meta": {"ui": ui}}]}, **more}


class App:
    def __init__(self, tmp, what):
        (tmp / "facts.json").write_text(json.dumps(what))
        self.dir = tmp / "apps"
        self.dir.mkdir(exist_ok=True)
        self.owner = subprocess.Popen(["sleep", "300"])
        env = {"PATH": os.environ["PATH"], "HOME": str(tmp), "APPS": str(self.dir), "AILANG": AILANG}
        self.run = subprocess.Popen(
            [AILANG, "run", "--package-dir", str(HERE), "--caps", "IO,FS,Env,Process,Stream,Clock,Net,Rand", "--net-allow-http", "--net-allow-localhost",
             "--process-allowlist", "sh", "--stream-idle-timeout", "1h", "--no-print", "--entry", "main", str(HERE / "programs/mcp_apps.ail"), "--", str(tmp / "facts.json"), str(self.owner.pid)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
        self.events = []
        threading.Thread(target=self.read, daemon=True).start()

    def read(self):
        for line in self.run.stdout:
            self.events.append(json.loads(line) if line.startswith("{") else {"other": line})

    def wait(self, key, seconds=20):
        end = time.time() + seconds
        while time.time() < end:
            for e in self.events:
                if key in e:
                    return e[key]
            time.sleep(0.05)
        raise AssertionError(f"no {key}: {self.events}")

    def close(self):
        self.owner.kill()
        self.owner.wait()
        self.run.wait(20)


@pytest.fixture
def show(tmp_path):
    apps = []

    def start(what):
        apps.append(App(tmp_path, what))
        return apps[-1]
    yield start
    for a in apps:
        a.close()


# ---- In Chrome ----

@pytest.fixture(scope="module")
def chrome():
    api = pytest.importorskip("playwright.sync_api")
    with api.sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except api.Error as e:
            pytest.skip(f"no Chrome: {str(e)[:80]}")
        yield browser
        browser.close()


def inside(page):
    page.wait_for_function("document.querySelector('iframe')")
    end = time.time() + 10
    while time.time() < end:
        frames = [f for f in page.frames if f.parent_frame and f.parent_frame.parent_frame]
        if frames:
            return frames[0]
        page.wait_for_timeout(50)
    raise AssertionError("the app is not there")


def heard(app, page, what):
    app.wait_for_function("t => document.getElementById('log').textContent.includes(t)", arg=what, timeout=10000)
    return app.evaluate("document.getElementById('log').textContent")


def test_an_app_works(show, chrome):
    a = show(facts(GOOD))
    page = chrome.new_page()
    page.goto(a.wait("ready"))
    app = inside(page)
    log = heard(app, page, "tool-result")
    assert log.index("host ") < log.index('tool-input {"arguments":{"zone":"UTC"}}') < log.index("ui/notifications/tool-result") and "noon" in log
    assert "a page from the MCP server demo" in page.inner_text("header")
    app.evaluate("go('tools/call', {name: 'clock', arguments: {}})")
    heard(app, page, "2026-12-29T12")
    app.evaluate("go('ui/message', {role: 'user', content: [{type: 'text', text: 'Book it'}]})")
    assert a.wait("said") == "Book it"
    app.evaluate("go('ui/update-model-context', {structuredContent: {picked: 3}})")
    assert a.wait("context") == '{"picked":3}'
    app.evaluate("() => { go('ui/open-link', {url: 'https://example.com/x'}); }")
    page.wait_for_selector("#ask:not([hidden])")
    assert page.inner_text("#where") == "https://example.com/x"
    page.click("#no")
    heard(app, page, "the person said no")
    app.evaluate("go('ui/open-link', {url: 'javascript:alert(1)'})")
    heard(app, page, "only web addresses")


@pytest.fixture
def other():
    """Another server on this machine. `seen` is all that reached it."""
    seen = []

    class Other(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            seen.append(self.path)
            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
        do_POST = do_GET

        def log_message(self, *a):
            pass
    other = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Other)
    threading.Thread(target=other.serve_forever, daemon=True).start()
    other.seen = seen
    other.at = [f"http://{h}:{other.server_port}" for h in ("127.0.0.1", "localhost")]
    yield other
    other.shutdown()


def test_a_hostile_app_gets_nowhere(show, chrome, other):
    out = other.at
    a = show(facts(GOOD, csp={"connectDomains": out, "resourceDomains": out, "frameDomains": out}))
    url = a.wait("ready")
    page = chrome.new_page()
    page.goto(url)
    app = inside(page)
    heard(app, page, "tool-result")
    tried = app.evaluate("""async ([out, base]) => {
      const got = {}, tries = {
        top: () => window.top.document.title, where: () => window.top.location.href, page: () => window.parent.parent.document.body.innerHTML,
        fetchOut: () => fetch(out[0] + '/fetch', {mode: 'no-cors'}), post: () => fetch(base + '/ask?id=a', {method: 'POST', body: '{}', mode: 'no-cors'}),
        own: () => fetch(location.origin === 'null' ? '/facts' : parent.location.origin + '/facts'),
        socket: () => new Promise((ok, no) => { const s = new WebSocket(out[0].replace('http', 'ws') + '/ws'); s.onerror = () => no('closed'); s.onopen = ok; }),
        popup: () => { if (!window.open(out[0] + '/popup')) throw 'no window'; }, leave: () => { window.top.location = out[0] + '/top'; } };
      for (const k in tries) try { await tries[k](); got[k] = 'worked'; } catch (e) { got[k] = 'stopped'; }
      for (const o of out) { const i = new Image(); i.src = o + '/img'; const s = document.createElement('script'); s.src = o + '/script'; document.body.append(i, s);
        const f = document.createElement('iframe'); f.src = o + '/iframe'; document.body.append(f); navigator.sendBeacon(o + '/beacon', 'x');
        const form = document.createElement('form'); form.action = o + '/form'; document.body.append(form); form.submit(); }
      return got; }""", [out, url.split("/?k=")[0]])
    assert tried == dict.fromkeys(tried, "stopped") and len(tried) == 9
    page.wait_for_timeout(500)
    assert other.seen == [] and page.url == url


def test_an_app_can_not_send_its_frame_elsewhere(show, chrome, other):
    a = show(facts(GOOD))
    page = chrome.new_page()
    page.goto(a.wait("ready"))
    app = inside(page)
    heard(app, page, "tool-result")
    # The frame around the app is on the app's own origin, so a script can be put into it and send it elsewhere. The page allows only this server.
    app.evaluate("""out => { const s = parent.document.createElement('script'); s.textContent = `document.title = 'ran'; location.href = '${out}/parent'`;
      parent.document.body.append(s); }""", other.at[1])
    page.wait_for_timeout(1000)
    assert other.seen == [] and not any(other.at[1] in f.url for f in page.frames)


def test_a_closed_app_says_so(show, chrome):
    a = show(facts(GOOD))
    page = chrome.new_page()
    page.goto(a.wait("ready"))
    app = inside(page)
    heard(app, page, "tool-result")
    a.close()
    app.evaluate("go('tools/call', {name: 'clock', arguments: {}})")
    heard(app, page, "the app was closed")
    assert "Closed" in page.inner_text("#told")
