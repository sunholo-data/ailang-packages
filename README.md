# AILANG Packages

Curated AILANG packages for production use. Extracted from real projects (docparse, e-commerce demos, streaming agents) to eliminate duplication and provide tested, reusable modules.

This is a **monorepo** — multiple packages live in one repository. Each package in `packages/` has its own `ailang.toml` manifest. You can depend on individual packages via registry versions, path deps, or git deps with `subdir`. For authoring, read [AGENTS.md](AGENTS.md) and run `ailang docs package-authoring` (see the [package skill](.agents/skills/ailang-packages/SKILL.md) for older binaries).

## Quick Start

### Registry dependencies (recommended for published packages)

Use `ailang install sunholo/auth@latest` to resolve a published release to an exact
version, then `ailang lock`. Not every package/version in this checkout has been
published; check `ailang search` and `ailang pkg info sunholo/auth` first.

### Git dependency (for versions available only in git)

```bash
ailang init package --name myorg/myapp
ailang add --git https://github.com/sunholo-data/ailang-packages --subdir packages/auth --tag main
ailang lock
```

### Clone + path dependency (for local development)

```bash
git clone https://github.com/sunholo-data/ailang-packages.git
cd my-project
ailang add --path ../ailang-packages/packages/auth
ailang lock
```

Then in your `.ail` files:

```ailang
import pkg/sunholo/gcp-auth/token (getAccessToken)
import pkg/sunholo/logging/logger (info, logError)

export func main() -> () ! {IO, FS, Net} =
  match getAccessToken() {
    Ok(token) => info("Authenticated successfully"),
    Err(e) => logError("Auth failed", e)
  }
```

## Available Packages

| Package | Description | Effects | AGENT.md |
|---------|-------------|---------|----------|
| [sunholo/gcp-auth](packages/gcp-auth/) | GCP ADC OAuth2 token exchange, project detection | FS, Net | [Guide](packages/gcp-auth/AGENT.md) |
| [sunholo/auth](packages/auth/) | API key validation, HMAC hashing, bearer token extraction | Pure | [Guide](packages/auth/AGENT.md) |
| [sunholo/http-helpers](packages/http-helpers/) | HTTP request builders, auth headers, JSON response parsing | Net | [Guide](packages/http-helpers/AGENT.md) |
| [sunholo/logging](packages/logging/) | Structured JSON logging (Cloud Run friendly) | IO | [Guide](packages/logging/AGENT.md) |
| [sunholo/config](packages/config/) | Config loading from env vars with validation | Env | [Guide](packages/config/AGENT.md) |
| [sunholo/testing-utils](packages/testing-utils/) | Test assertion helpers (assertEqual, assertOk, etc.) | Pure | [Guide](packages/testing-utils/AGENT.md) |
| [sunholo/firestore](packages/firestore/) | Firestore REST API client — CRUD, queries, field encoding | Net, FS, Env | [Guide](packages/firestore/AGENT.md) |
| [sunholo/deontic](packages/deontic/) | Verified contract reasoning: obligations, notice-and-cure, waiver, force majeure, termination — pure event fold with Z3-proved settlement math | Pure (IO in demo only) | [Guide](packages/deontic/AGENT.md) |
| [sunholo/celestial](packages/celestial/) | Pure solar-system mechanics: Kepler, JPL approximate planet and satellite elements, Earth-Moon barycentre split (DE440), frames and IAU poles, light time, Newtonian gravity, reflected light and planetary rings | Pure (IO in `_smoke.ail` only) | [Guide](packages/celestial/AGENT.md) |
| [sunholo/observe](packages/observe/) | Pure observation maths: light-cone geometry at c = 1 (static sources, signal catch-up, link windows, the home rate); photon budgets in SI (blackbody photon rate, planet contrast, zodiacal background, SNR and integration time, inner working angle); the radio link budget and its reach; waste-heat infrared excess; and a labelled game model of belief (Bayes over eight planet states, with false positives) | Pure (IO in `_smoke.ail` only) | [Guide](packages/observe/AGENT.md) |
| [sunholo/specstore](packages/specstore/) | Tagging specifications as files: a YAML standard (decided / proposed / open rules) drives the checks, the readable guide and an .xlsx view of versioned specs and QA rounds; IFC-labelled structure audit; Z3-proved version and QA rules | IO, FS, Env, Declassify | [Guide](packages/specstore/AGENT.md) |
| [sunholo/decisions](packages/decisions/) | Typed decisions from TypeSafe Jev (System One): Noul/Choice/Score + JSON-structured variants, distribution analytics, three-way detection gating, composite scores, ML features, self-consistency | Net, Env (IO in `_smoke.ail` only) | [Guide](packages/decisions/AGENT.md) |

### Harness Packages

Parts for building a coding agent or any other chat program. Start with `new_harness`, which makes one with the parts you choose, or copy `harness_starter`.

| Package | Description | Effects | AGENT.md |
|---------|-------------|---------|----------|
| [sunholo/harness_starter](packages/harness-starter/) | A small coding agent in one file, to copy and change | IO, FS, Env, Process, Stream, SharedMem, Clock | [Guide](packages/harness-starter/AGENT.md) |
| [sunholo/new_harness](packages/new-harness/) | Answer a few questions and get a coding agent of your own | IO, FS, Env, Process | [Guide](packages/new-harness/AGENT.md) |
| [sunholo/anthropic_messages](packages/anthropic-messages/) | Claude's Messages API: streaming, tools, caching, reasoning kept between steps | Stream, SharedMem | [Guide](packages/anthropic-messages/AGENT.md) |
| [sunholo/gemini_messages](packages/gemini-messages/) | Gemini's Interactions API: streaming, tools, reasoning kept between steps | Stream | [Guide](packages/gemini-messages/AGENT.md) |
| [sunholo/openai_responses](packages/openai-responses/) | OpenAI's Responses API: streaming, tools, reasoning kept between steps | Stream, SharedMem | [Guide](packages/openai-responses/AGENT.md) |
| [sunholo/background_jobs](packages/background-jobs/) | Commands and helpers that run while an agent goes on, and tell it when they end | FS, Process, Clock | [Guide](packages/background-jobs/AGENT.md) |
| [sunholo/coding_tools](packages/coding-tools/) | Read, write, edit, bash, grep and glob, with two ways to edit | FS, Process | [Guide](packages/coding-tools/AGENT.md) |
| [sunholo/compaction](packages/compaction/) | Keeps long conversations inside the model's limit; swap in your own method | Pure | [Guide](packages/compaction/AGENT.md) |
| [sunholo/context](packages/context/) | Show what a model's context is made of: conversation, skills, tools and instructions | Pure | [Guide](packages/context/AGENT.md) |
| [sunholo/documents](packages/documents/) | Reads PDF, Office and e-book files, scans and pictures of text as Markdown, on this machine and without a model | FS, Process | [Guide](packages/documents/AGENT.md) |
| [sunholo/extensions](packages/extensions/) | The model writes its own tools and hooks as AILANG files, and uses them at once | FS, Process | [Guide](packages/extensions/AGENT.md) |
| [sunholo/mcp_servers](packages/mcp-servers/) | MCP servers for agents: reads `mcp.json`, starts local servers, calls and signs in to remote ones | IO, FS, Env, Process, Stream, SharedMem, Clock, Net, Rand | [Guide](packages/mcp-servers/AGENT.md) |
| [sunholo/mcp_login](packages/mcp-login/) | Signs in to remote MCP servers through the browser, and keeps the token fresh | IO, FS, Process, Clock, Net, Rand | [Guide](packages/mcp-login/AGENT.md) |
| [sunholo/model_choice](packages/model-choice/) | Short names for models, a list of your own, and keys fetched by a command | FS, Env, Process | [Guide](packages/model-choice/AGENT.md) |
| [sunholo/acp](packages/acp/) | Editors and other programs drive your agent: the Agent Client Protocol, agent side | IO, Stream, Process | [Guide](packages/acp/AGENT.md) |
| [sunholo/permissions](packages/permissions/) | Ask the person before a command runs or a file outside the project changes | IO, FS, Env, Process, Clock | [Guide](packages/permissions/AGENT.md) |
| [sunholo/progress](packages/progress/) | Notices when a model goes round in circles, and says what it has done so far | none | [Guide](packages/progress/AGENT.md) |
| [sunholo/questions](packages/questions/) | An agent asks the person to choose; their next message is the answer | none | [Guide](packages/questions/AGENT.md) |
| [sunholo/replay](packages/replay/) | Tries other limits on a conversation that already happened, without a model | none | [Guide](packages/replay/AGENT.md) |
| [sunholo/sessions](packages/sessions/) | Saves a conversation as it happens, goes on with it later, and goes back to an earlier message | FS, Clock | [Guide](packages/sessions/AGENT.md) |
| [sunholo/skills](packages/skills/) | Folders of instructions (`SKILL.md`) an agent opens only when a job needs them | FS | [Guide](packages/skills/AGENT.md) |
| [sunholo/subagents](packages/subagents/) | Hands parts of a job to helpers that work at once | FS, IO, Process, Stream | [Guide](packages/subagents/AGENT.md) |
| [sunholo/todo](packages/todo/) | A to-do list an agent keeps while it works, read back from its conversation | none | [Guide](packages/todo/AGENT.md) |
| [sunholo/undo](packages/undo/) | Takes back the file changes an agent made for the last message or several, and redoes them | FS | [Guide](packages/undo/AGENT.md) |
| [sunholo/usage](packages/usage/) | Counts the tokens an agent used, and about what they cost, from its saved conversations | FS | [Guide](packages/usage/AGENT.md) |
| [sunholo/web_pages](packages/web-pages/) | Reads a web page, a PDF or an Office file as Markdown, and searches with the service you have a key for | Net, Env, FS, Process | [Guide](packages/web-pages/AGENT.md) |
| [sunholo/terminal_ui](packages/terminal-ui/) | Terminal layout, Markdown, input boxes, widgets, event replay | IO, Env | [Guide](packages/terminal-ui/AGENT.md) |
| [sunholo/tern_surface](packages/tern-surface/) | Native components in the Tern terminal, clicks and edits, and A2UI cards with working controls | Pure | [Guide](packages/tern-surface/AGENT.md) |

### Billing Packages (DocParse)

| Package | Description | Effects | AGENT.md |
|---------|-------------|---------|----------|
| [sunholo/billing_entitlements](packages/billing-entitlements/) | Plan catalog, entitlement resolution, quota checks, usage deltas | Pure | [Guide](packages/billing-entitlements/AGENT.md) |
| [sunholo/billing_proposals](packages/billing-proposals/) | Payment proposal lifecycle for AI-assisted and human billing | Pure | [Guide](packages/billing-proposals/AGENT.md) |
| [sunholo/billing_store](packages/billing-store/) | Firestore CRUD for billing records (customers, subscriptions, usage) | Net, FS, Env | [Guide](packages/billing-store/AGENT.md) |
| [sunholo/billing_stripe](packages/billing-stripe/) | Stripe adapter: checkout, portal, webhooks, event mapping | Net, Env | [Guide](packages/billing-stripe/AGENT.md) |
| [sunholo/billing_service_api](packages/billing-service-api/) | HTTP handlers for billing Cloud Run service | Net, FS, Env, IO | [Guide](packages/billing-service-api/AGENT.md) |
| [sunholo/external_backend](packages/external-backend/) | Run external subprocesses that emit JSON; typed Result errors with stderr capture | Process | [Guide](packages/external-backend/AGENT.md) |

## Discord and agent/UI protocols (local development)

| Package | Purpose |
|---|---|
| [sunholo/discord](packages/discord/AGENT.md) | Bot REST v10 client, messages, replies, pagination and structured errors |
| [sunholo/agui](packages/agui/AGENT.md) | Pure AG-UI event codecs and sequential run validation |
| [sunholo/a2ui](packages/a2ui/AGENT.md) | Existing component builders plus additive A2UI 0.9.1 envelopes/review surfaces |

These changes are developed against the local `ailang-demos/discord` CLI/MCP app.
New versions are not yet registry releases. Use path dependencies during development.
The demo contains the cross-package and upstream schema/SDK integration suite.

## AGENT.md — AI Discovery

Each package includes an `AGENT.md` file — a structured guide for AI agents explaining:
- **When to use** the package
- **Quick start** code example
- **Exported functions** table with signatures
- **Common patterns** and integration advice

AI agents: read the `AGENT.md` for any package you add as a dependency.

## Monorepo Structure

This repo contains multiple packages. Use `subdir` to select specific packages:

```
ailang-packages/
  packages/
    auth/           # sunholo/auth
    gcp-auth/       # sunholo/gcp-auth (depends on auth)
    http-helpers/   # sunholo/http-helpers
    logging/        # sunholo/logging
    config/         # sunholo/config
    testing-utils/  # sunholo/testing-utils
    firestore/      # sunholo/firestore
    billing-entitlements/  # sunholo/billing_entitlements
    billing-proposals/     # sunholo/billing_proposals
    billing-store/         # sunholo/billing_store
    billing-stripe/        # sunholo/billing_stripe
    billing-service-api/   # sunholo/billing_service_api
    decisions/            # sunholo/decisions
```

### Using git deps with subdir

```toml
[dependencies]
"sunholo/auth" = { git = "https://github.com/sunholo-data/ailang-packages", subdir = "packages/auth", tag = "main" }
"sunholo/logging" = { git = "https://github.com/sunholo-data/ailang-packages", subdir = "packages/logging", tag = "main" }
```

The AILANG package system supports multiple packages per repo via the `subdir` field. You don't need one repo per package.

## How It Works

Each package has an `ailang.toml` manifest declaring its name, exports, effects, and dependencies. The `ailang.lock` file pins content hashes for reproducible builds.

Dependency modes:
- **Registry deps** — published versions pinned in the manifest and lockfile
- **Path deps** (`{ path = "../..." }`) — local, for development
- **Git deps** (`{ git = "url", subdir = "...", tag = "..." }`) — remote, version-pinned

## Contributing

To add a package:

1. Create `packages/your-package/ailang.toml` with `sunholo/name` format
2. Add `.ail` source files with `module sunholo/name/module` declarations
3. **Use underscores** in module paths (not hyphens): `sunholo/billing_store`, not `sunholo/billing-store`
4. **Use `export type`** for any types other packages will use: `export type MyRecord = { ... }`
5. **Use `./`** for sibling modules in the same package and **`pkg/`** for external package imports
6. List exported modules in `[exports].modules`
7. Declare max effects in `[effects].max`
8. Add `ai_summary` in `[metadata]` for agent discovery
9. Write `AGENT.md` with usage guide for AI agents
10. **Validate**: `ailang lock`, then `ailang pkg quality .` — the report the registry validator runs on upload (compile, Z3 contracts, interface identity, effects, release description, docs, pure ratio) plus your tests and `_smoke.ail` executed locally. `--strict` makes warnings block; exit 2 means `ailang publish` will refuse. Run inline tests in their source files too (`ailang test path/to/module.ail`); package test discovery targets `*_test.ail`. Review the printed counts, including `PUB016` (contracts Z3 could not encode — not proofs).
11. Add meaningful `requires`/`ensures`, native tests/properties, and effect budgets where applicable. Add a `## <version>` section to `CHANGELOG.md` and `[release] kind` (gates from ailang v0.41.0), and `[metadata] repository` = this package's GitHub tree URL (the `pkg:<name>` inbox agent is derived from it).
12. Test with `ailang add --path` or `ailang add --git` from a test project

### Critical Conventions

```ailang
-- Module names use underscores (directory can have hyphens)
module sunholo/billing_store/customers_repo

-- Import Ok/Err explicitly (not in prelude)
import std/result (Ok, Err)

-- Use ./ for siblings in SAME package (preferred)
import ./entitlements_repo (getEntitlements)

-- Use pkg/ for EXTERNAL package dependencies
import pkg/sunholo/firestore/client (getDoc, setDoc)

-- Export types that other packages will reference
export type Customer = { name: string, email: string }
```

Before publishing, run the relevant runtime/integration and contract verification checks. `ailang publish --dry-run` creates and validates packaging locally; it does not run the remote validator or replace those checks. Publish dependencies before dependents when releasing new versions.

## Maintenance evidence benchmark

[`sunholo/maintenance_bench`](packages/maintenance-bench/README.md) is an experimental AILANG data-science instrument for real project histories: explicit Git/gh collection, reviewed repair/feature annotations, censored cohorts, artifact touch frequencies, descriptive language comparisons, frozen expected results and repeatable scale checks. It makes no general language-quality claim. Source/quality documentation and the data-science gap ledger live with the package; registry publication is a separate release step.

## Licence and credits

Unless a package says otherwise, the code here is licensed under the [Apache License 2.0](LICENSE). Many packages build on the ideas, methods, data or code of other open-source projects. Each of those packages lists its sources in the `Credits` section of its `AGENT.md` and in `CREDITS.toml`. None of the packages is affiliated with or endorsed by the projects they credit. Contributors: see the [porting policy](docs/porting-policy.md).
