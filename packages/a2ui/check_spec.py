"""Checks this package against a checkout of a2ui-project/a2ui: python check_spec.py <checkout>
What it writes (_smoke.ail) must match the official schema, and it must read every official example."""
import glob, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

import jsonschema._keywords
import regex
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

jsonschema._keywords.re = regex  # the schema uses \p{...}, which `re` can't read
HERE, SPEC = os.path.dirname(os.path.abspath(__file__)), sys.argv[1]
WEB = "https://a2ui.org/specification/v1_0/"


def run(program, text=""):
    return subprocess.run(["ailang", "run", "--quiet", "--package-dir", HERE, "--caps", "IO", "--no-print", "--entry", "main", f"{HERE}/{program}"],
                          input=text, capture_output=True, text=True, timeout=60)


docs = {os.path.basename(f): json.load(open(f)) for f in [*glob.glob(f"{SPEC}/specification/v1_0/json/*.json"), f"{SPEC}/catalogs/basic/v1/catalog.json"]}
registry = Registry()
for name, doc in docs.items():
    if "$schema" in doc:
        for uri in {doc.get("$id", WEB + name), WEB + name, f"{WEB}catalogs/basic/{name}"}:
            registry = registry.with_resource(uri, Resource.from_contents(doc))
to_renderer = Draft202012Validator(docs["agent_to_renderer.json"], registry=registry)
to_agent = Draft202012Validator(docs["renderer_to_agent.json"], registry=registry, format_checker=FormatChecker())
component = Draft202012Validator({"$ref": docs["catalog.json"]["$id"] + "#/$defs/anyComponent"}, registry=registry)

bad = []
messages = [json.loads(line) for line in run("_smoke.ail").stdout.splitlines() if line.startswith("{")]
for m in messages:
    bad += [f"{json.dumps(m)[:200]}: {e.message[:300]}" for e in (to_agent if "action" in m else to_renderer).iter_errors(m)]
    for part in ("createSurface", "updateComponents"):
        for c in m.get(part, {}).get("components", []):
            bad += [f"{json.dumps(c)}: {e.message[:300]}" for e in component.iter_errors(c)]
if len(messages) != 11:
    bad.append(f"_smoke.ail wrote {len(messages)} messages, not 11")
if component.is_valid({"id": "x", "component": "TextField", "label": "no value"}):
    bad.append("the check let a wrong component through")


def read(path):
    p = run("show.ail", "\n".join(map(json.dumps, json.load(open(path))["messages"])) + "\n")
    wrong = p.returncode or not p.stdout.strip() or "can't show" in p.stdout or "has no root" in p.stdout
    return f"{os.path.basename(path)}: exit {p.returncode} {p.stdout[:200]} {p.stderr[-300:]}" if wrong else None


examples = sorted(glob.glob(f"{SPEC}/catalogs/basic/v1/examples/*.json"))
with ThreadPoolExecutor(4) as pool:
    bad += filter(None, pool.map(read, examples))
if len(examples) < 40:
    bad.append(f"only {len(examples)} examples found")
print("\n".join(bad) or f"OK: {len(messages)} messages match the schema, {len(examples)} examples read")
sys.exit(bool(bad))
