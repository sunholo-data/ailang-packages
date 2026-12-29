"""Makes template.ail from ../harness-starter/main.ail: the same text, with marks round what belongs to a part.
Run it after the starter changes. Every mark must be found exactly as often as it says, so a change can't slip by."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent


def marked(s):
    def whole(part, *starts):  # whole lines, or blocks from such a line up to the next blank one
        nonlocal s
        for a in starts:
            assert s.count(a) == 1, (part, s.count(a), a)
            i = s.index(a)
            j = s.index("\n", i) + 1
            s = s[:i] + f"⟦{part}:" + s[i:j] + "⟧" + s[j:]

    def block(part, start, end):  # up to, not including, `end`
        nonlocal s
        assert s.count(start) == 1, (part, s.count(start), start)
        i = s.index(start)
        j = s.index(end, i)
        s = s[:i] + f"⟦{part}:" + s[i:j] + "⟧" + s[j:]

    def swap(old, new, n=1):
        nonlocal s
        assert s.count(old) == n, (s.count(old), old)
        s = s.replace(old, new)

    # Effects
    s = s.replace(", Net, Rand}", ", Net⟦mcp:, Rand⟧}")
    # Imports
    whole("web", "import pkg/sunholo/web_pages/web")
    whole("mcp", "import pkg/sunholo/mcp_servers/config", "import pkg/sunholo/mcp_servers/offer", "import pkg/sunholo/mcp_servers/pool", "import pkg/sunholo/mcp_servers/signin")
    whole("skills", "import pkg/sunholo/skills/file", "import pkg/sunholo/skills/folder")
    whole("helpers", "import pkg/sunholo/subagents/pool", "import pkg/sunholo/subagents/task", "import pkg/sunholo/worker_rpc/env")
    whole("todo", "import pkg/sunholo/todo/list")
    whole("questions", "import pkg/sunholo/questions/ask")
    whole("undo", "import pkg/sunholo/undo/journal", "import pkg/sunholo/undo/store")
    swap("calls (Action, Write, Edit, EditLines, decodeAction, schemas)", "calls (⟦undo:Action, Write, Edit, EditLines, ⟧decodeAction, schemas)")
    swap("log (Entry, Said, Counted, fromHarness, isPerson, message, messages, toolResult, sent, leftOut)", "log (Entry, Said, Counted, ⟦undo:fromHarness, ⟧⟦questions:isPerson, ⟧message, ⟦todo|questions:messages, ⟧toolResult, sent, leftOut)")
    swap("file (Extension, changes, commandOf, findTool, withBuiltIns)", "file (Extension, changes, ⟦skills|undo|mcp:commandOf, ⟧findTool, withBuiltIns)")
    swap("file (Session, changesAt, pickTurn, rewindNews, stepsBy, turnRows)", "file (Session, ⟦undo:changesAt, pickTurn, rewindNews, ⟧stepsBy⟦undo:, turnRows⟧)")
    swap("Store (add, folder, keepStep, latest, rewind, turn, turns, useModel)", "Store (add, folder, keepStep, latest, ⟦undo:rewind, turn, turns, ⟧useModel)")
    swap("import std/list (map, forEachE, foldlE, drop, dropWhile, filter, last, length as listLength)", "import std/list (⟦helpers:map, ⟧forEachE, foldlE, drop, ⟦helpers:dropWhile, ⟧filter, last, length as listLength)")
    # The setup
    swap("host: Host, undo: Place, skills: [Skill], asks: bool, mcp: Mcp.Place, servers: [Server], found: [Found], search: Option[Search] }", "host: Host⟦undo:, undo: Place⟧⟦skills:, skills: [Skill]⟧⟦questions:, asks: bool⟧⟦mcp:, mcp: Mcp.Place, servers: [Server], found: [Found]⟧⟦web:, search: Option[Search]⟧ }")
    swap("${catalog(s.skills, 600)}", "⟦skills:${catalog(s.skills, 600)}⟧")
    # Tools
    whole("skills", '  "skill" => SkillFolder.open')
    whole("todo", '  "todo" => Todo.take')
    whole("questions", '  "ask" => Ask.take')
    block("undo", "    let action = decodeAction(", "  }\n}\n\n-- The environment variables that")
    swap("    done.result\n⟧", '    done.result\n⟧⟦!undo:    run(decodeAction(c.name, c.arguments), { edit: "text", seen: "", keep: s.host.keep }, noCheck)\n⟧')
    swap("that commands, extensions and MCP servers get besides", "that commands⟦mcp:, extensions and MCP servers⟧⟦!mcp: and extensions⟧ get besides")
    block("undo", "-- The file a call changes, so", "-- ---- Extensions")
    swap('  None => if c.name == "task" && s.command != "" then help(s, c.arguments) else match Mcp.callWithCards(s.mcp, s.found, 12, c.name, c.arguments) { Some(a) => showCards(a), None => match Web.call(s.search, c.name, c.arguments) { Some(out) => out, None => use(s, c, chat.log) } }',
         '  None => ⟦helpers:if c.name == "task" && s.command != "" then help(s, c.arguments) else ⟧⟦mcp:match Mcp.callWithCards(s.mcp, s.found, 12, c.name, c.arguments) { Some(a) => showCards(a), None => ⟧⟦web:match Web.call(s.search, c.name, c.arguments) { Some(out) => out, None => ⟧use(s, c, chat.log)⟦web: }⟧⟦mcp: }⟧')
    block("mcp", "-- Draws the cards a tool sent", "-- ---- Helpers: parts")
    block("helpers", "-- ---- Helpers: parts", "-- ---- The screen")
    swap('arguments: ["-m", s.model, "--undo", s.undo.dir, "--helper", brief(t)]', 'arguments: ["-m", s.model, ⟦undo:"--undo", s.undo.dir, ⟧"--helper", brief(t)]')
    # The loop
    swap(" ++ Web.tools(s.search)", "⟦web: ++ Web.tools(s.search)⟧")
    swap(' ++ (if s.command == "" then [] else [helperTool(rules()), Todo.tool()])', '⟦helpers: ++ (if s.command == "" then [] else [helperTool(rules())⟦todo:, Todo.tool()⟧])⟧⟦!helpers:⟦todo: ++ [Todo.tool()]⟧⟧')
    swap(" ++ (if s.asks then [Ask.tool()] else [])", "⟦questions: ++ (if s.asks then [Ask.tool()] else [])⟧")
    swap(" ++ (if s.skills == [] then [] else [Skills.tool()])", "⟦skills: ++ (if s.skills == [] then [] else [Skills.tool()])⟧")
    swap(" ++ Offer.schemas(s.found, 12)", "⟦mcp: ++ Offer.schemas(s.found, 12)⟧")
    swap("goOnOrAsk(s, foldlE(", "⟦questions:goOnOrAsk⟧⟦!questions:answer⟧(s, foldlE(")
    block("questions", "-- A question ends the turn", "⟦LAST")if "⟦LAST" in s else block("questions", "-- A question ends the turn", "pure func lastWords")
    block("helpers", "pure func lastWords", "-- One line from the person")
    # What the person types
    swap("-- One line from the person, except /rewind, /login and /logout: /undo, /redo, /todo, a /skill with what to do, or a message for the model.", "-- One line from the person⟦undo:⟦mcp:, except /rewind, /login and /logout⟧⟦!mcp:, except /rewind⟧⟧⟦!undo:⟦mcp:, except /login and /logout⟧⟧: ⟦undo:/undo, /redo, ⟧⟦todo:/todo, ⟧⟦skills:a /skill with what to do, or ⟧a message for the model.")
    whole("undo", '  "/undo" => turnedBack', '  "/redo" => turnedBack')
    block("todo", '  "/todo" => {', "  _ => {\n⟦" if False else "  _ => {\n    let _ = Undo.begin")
    block("undo", "    let _ = Undo.begin", "    let called = match")
    said = 'answer(s, say(chat, Said(message("user", Ask.answer(unanswered(chat), line)))), 50)'
    plain = 'answer(s, say(chat, Said(message("user", ⟦questions:Ask.answer(unanswered(chat), line)⟧⟦!questions:line⟧))), 50)'
    block("skills", "    let called = match", "  }\n}\n\n-- The model is told too")
    swap("None => " + said + "\n    }\n⟧", "None => " + plain + "\n    }\n⟧⟦!skills:    " + plain + "\n⟧")
    block("undo", "-- The model is told too, or it", "-- With the tools the MCP")
    whole("undo", '      Some(("rewind", n)) =>')
    whole("mcp", '      Some(("login", words)) =>', '      Some(("logout", words)) =>')
    block("mcp", "-- With the tools the MCP servers offer now", "func talk(")
    i = s.index("match commandOf(line) {\n⟦undo:      Some((\"rewind\"")
    j = s.index("\n  }\n}\n\ntype Options")
    s = s[:i] + "⟦undo|mcp:" + s[i:j] + "⟧" + s[j:]
    swap("\n    }⟧\n  }\n}\n\ntype Options", "\n    }⟧⟦!undo:⟦!mcp:talk(s, respond(s, chat, line))⟧⟧\n  }\n}\n\ntype Options")
    # Options
    swap("type Options = { said: string, undo: string, resume: bool, helper: bool,", "type Options = { said: string, ⟦undo:undo: string, ⟧resume: bool, ⟦helpers:helper: bool, ⟧")
    s = s.replace("⟦helpers:helper: bool, ⟧ list", "⟦helpers:helper: bool, ⟧list")
    whole("undo", '  "--undo" :: dir')
    whole("helpers", '  "--helper" :: rest')
    swap(', undo: "", resume: false, helper: false, list', ', ⟦undo:undo: "", ⟧resume: false, ⟦helpers:helper: false, ⟧list')
    # Starting
    whole("web", "  -- Which service searches the web")
    swap('match Web.open(getEnvOr("WEB_SEARCH", "")) { Err(e) => Err(e), Ok(search) => if', '⟦web:match Web.open(getEnvOr("WEB_SEARCH", "")) { Err(e) => Err(e), Ok(search) => ⟧if')
    swap("\n  }) }\n}\n", "\n  })⟦web: }⟧\n}\n")
    swap('session: "", asks: false,', 'session: "",⟦questions: asks: false,⟧')
    swap('    mcp: { dir: "${h.dir}/mcp", id: show(getPid()), keep: kept(getEnvOr("HARNESS_KEEP", "")), client: "harness-starter", page: "", apps: false }, servers: [], found: [], search: search,\n',
         '⟦web|mcp:    ⟦mcp:mcp: { dir: "${h.dir}/mcp", id: show(getPid()), keep: kept(getEnvOr("HARNESS_KEEP", "")), client: "harness-starter", page: "", apps: false }, servers: [], found: [],⟧⟦web:⟦mcp: ⟧search: search,⟧\n⟧')
    swap("hooks: [onCall(), onResult()] },\n", "hooks: [onCall(), onResult()] }⟦undo|skills:,⟧\n")
    swap('    undo: { dir: "", cwd: getEnvOr("PWD", ""), by: show(getPid()) },\n', '⟦undo:    undo: { dir: "", cwd: getEnvOr("PWD", ""), by: show(getPid()) }⟦skills:,⟧\n⟧')
    block("skills", "    -- Your own first, so a project can't", "  })⟦web")
    block("mcp", "        -- A project's own .mcp.json", "        begin({ s |")
    swap("begin({ s | servers: servers ++ more, found: found ++ docs }, o, old, c)", "begin(⟦mcp:{ s | servers: servers ++ more, found: found ++ docs }⟧⟦!mcp:s⟧, o, old, c)")
    whole("mcp", "        Mcp.stop(s.mcp, servers ++ more)")
    swap("  if o.helper then {\n", "  ⟦helpers:if o.helper then {\n")
    swap('answer({ s0 | command: "", undo: { s0.undo | dir: o.undo } }, say', 'answer({ s0 | command: ""⟦undo:, undo: { s0.undo | dir: o.undo }⟧ }, say')
    swap("  } else match open(s0, old, c) {", "  } else ⟧match open(s0, old, c) {")
    swap('{ s0 | session: path, undo: { s0.undo | dir: "${path}.undo" } }', '{ s0 | session: path⟦undo:, undo: { s0.undo | dir: "${path}.undo" }⟧ }')
    swap("{ showQuestions(unanswered(chat)); talk({ s | asks: true }, chat) }", "⟦questions:{ showQuestions(unanswered(chat)); talk({ s | asks: true }, chat) }⟧⟦!questions:talk(s, chat)⟧")
    return s


def render(t, on):  # the same as `render` in plan.ail, for checking it
    out, i, keep = "", 0, [True]
    for m in re.finditer(r"⟦([a-z|!]+):|⟧", t):
        out += t[i:m.start()] if all(keep) else ""
        i = m.end()
        if m[1] is None:
            keep.pop()
        else:
            keep.append(any((p[1:] not in on) if p[0] == "!" else p in on for p in m[1].split("|")))
    assert len(keep) == 1
    return out + t[i:]


def literal(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("${", "\\${") + '"'


def versions():
    import tomllib
    of = lambda d: tomllib.loads((HERE.parent / d / "ailang.toml").read_text())
    return [(name, of(d["path"].removeprefix("../"))["package"]["version"]) for name, d in of("harness-starter")["dependencies"].items()]


def template(starter):
    lines = marked(starter).split("\n")
    return "module sunholo/new_harness/template\n\n-- Made by mark.py from harness_starter. Don't change it by hand.\nimport std/string (join)\n\nexport pure func starter() -> string ! {}\nensures { result != \"\" }\n= join(\"\\n\", [\n" + ",\n".join("  " + literal(l) for l in lines) + "\n])\n\n-- The packages it is built from, with the versions this was made with.\nexport pure func versions() -> [(string, string)] ! {}\nensures { result != [] }\n= [\n" + ",\n".join(f'  ("{n}", "{v}")' for n, v in versions()) + "\n]\n"


PARTS = ["web", "mcp", "helpers", "skills", "todo", "questions", "undo"]
STARTER = HERE.parent / "harness-starter/main.ail"
if __name__ == "__main__":
    text = STARTER.read_text()
    assert render(marked(text), PARTS) == text
    (HERE / "template.ail").write_text(template(text))
    print("ok")
