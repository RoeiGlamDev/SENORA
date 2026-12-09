# Design skills in this project

Four third-party design skills, copied here on 9 December 2026 at fixed commits after a security read.
They are plain copies: nothing updates them automatically, so what runs is exactly what was checked.
To update one, read the new version first, then replace its folder and change the commit below.

| Skill | Source | Commit | License | What it is |
|---|---|---|---|---|
| `hallmark/` | github.com/Nutlope/hallmark (`skills/hallmark`) | `04977e15f3df` | MIT | Design skill for new pages that look made, not generated. |
| `unslop/` | github.com/heydamir/unslop (`skills/unslop`) | `8091f22aaf30` | CC-BY-4.0 (credit: Damir Sokolovsky) | Turns AI-looking UI into a designed interface. |
| `hairline-create/`, `hairline-adopt/` | github.com/lucasmarkes/hairline (`skills/`) | `034f4bf9902c` | MIT | Draws one isometric line figure that answers the pointer, as a single HTML file. |
| `astryx/` | github.com/meta/astryx (`plugins/astryx/skills/astryx`) | `b7e43d965718` | MIT | Points agents at Meta's Astryx React design system and its `astryx` command. |

## What the security read found

- No hooks, no MCP servers, no telemetry or analytics in any of the four.
- Scripts only run when a skill is used, and they work on local files with Node and a local browser.
- Network use, all of it optional:
  - Hallmark `scripts/theme.mjs photos --save` downloads public photos from Wikimedia Commons.
  - Hallmark `scripts/imagegen.mjs` calls Together AI (`api.together.xyz`) **only if** `TOGETHER_API_KEY` is set. It is not set here. Without it, nothing is sent.
  - Hairline `look.mjs` installs `playwright-core` from npm into a cache folder, once, to take a preview picture.
  - Astryx's skill tells agents to install `@astryxdesign/cli` from npm when a project uses Astryx. This project does not.
- Hallmark ships an optional edit-time lint hook (`scripts/install-hook.mjs`). It is **not** installed.
- Left out on purpose: Hallmark's test fixtures (`scripts/fixtures`).

## Not installed: 21st.dev Magic MCP

github.com/21st-dev/magic-mcp (commit `4c9de1cef4d4`) is a connection to a hosted server at `21st.dev/api/mcp`.
It needs a 21st.dev account, and every search or generation sends the request to their servers.
Some of its skills publish components and themes to the public 21st.dev library.
That does not fit "no data leaves the project", so it was left out.
