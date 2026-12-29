# Developer Research Skills

Developer Research Skills brings research into the planning conversation with your coding agent. Describe what you want to build as you normally would. Once the goal, input, and expected output are clear, the agent can spot an open design question and bring back a published approach, an open-source component, or a reusable agent skill before you settle on an architecture. You don’t have to know what to search for or ask the agent to look it up.

[Chinese version](./README-zh.md)

![Research while you plan: a short-drama editor, the HIVE paper, and a cut that keeps the silent reaction](./developer-research-skills-cover.png)

## What this looks like in a project

> I want to build an automatic editor for short dramas. A user uploads an episode and gets a clip of its most compelling moment.

A first design might score lines of dialogue and cut around the highest-scoring line. But what if the highlight is someone silently recognizing an old friend? In this example, `using-dev-research` routes the question to `paper-finding`, which surfaces HIVE. The paper combines visual cues and dialogue to identify highlights, then chooses the opening and ending around each one. [Wang et al., EMNLP 2025 Industry Track](https://aclanthology.org/2025.emnlp-industry.185/)

That gives the developer a concrete choice to test. On one episode, compare the dialogue-based cut with a cut that keeps the setup line and the silent reaction. Can a viewer who has never seen the episode tell who recognized whom? The agent can also use `tool-finding` to look for a shot detector that already returns timestamps, so the prototype can reuse that part.

## Which design questions can the agent investigate?

| Design question | What the skills bring back |
| --- | --- |
| **Which design has research behind it?** | `paper-finding` finds frameworks evaluated on tasks like yours. It identifies the stages the authors tested, the baseline, the measured outcome and the conditions you need to reproduce. |
| **Who has built something similar?** | `tool-finding` traces a comparable open-source project's design to source files or design documents. You can see where modules meet, what data passes between them and which choices fit your constraints. |
| **Which steps can I reuse?** | `tool-finding` checks an existing component's interface, dependencies and license. `skill-finding` checks a specific agent skill, its required tools and its fit with your host. Both help you decide what you can adopt and what needs adapting. |

`tool-finding` and `skill-finding` only recommend projects with at least 10,000 verified GitHub stars. For a skill, the count belongs to the repository containing its `SKILL.md`. If no match reaches the threshold, the report returns no recommendations.

The finders return reports in your preferred language with original sources, comparisons and remaining checks. In the v1.1.1 example, the paper supplied a quality–latency comparison, Pyserini showed the index boundary, and an independent local check exercised SQLite FTS5. The testing skill was reviewed at source level. [Worked example and reproducible check](docs/local-search-case.md)

## Install and update from GitHub

Choose your coding agent below. Run the commands in a terminal, except for Kimi's chat command and Cursor's UI. Lines containing `&&` work in Bash, zsh, or PowerShell 7. After installation, open a fresh project session and try the short-drama prompt above. The three finders require Python 3.11 or later.

| Coding agent | Install | Update |
| --- | --- | --- |
| [Codex](https://developers.openai.com/plugins/build/plugins) | `codex plugin marketplace add kentozzh/dev-research-skills && codex plugin add dev-research-skill@dev-research` | `codex plugin marketplace upgrade dev-research && codex plugin add dev-research-skill@dev-research` |
| [Claude Code](https://code.claude.com/docs/en/discover-plugins) | `claude plugin marketplace add kentozzh/dev-research-skills && claude plugin install dev-research-skill@dev-research` | `claude plugin marketplace update dev-research && claude plugin update dev-research-skill@dev-research` |
| [Cursor](https://cursor.com/docs/plugins) | In Customize or a team marketplace with GitHub import, choose **Import from Repo**, paste `https://github.com/kentozzh/dev-research-skills`, then install **Dev Research Skills**. | Choose **Refresh** in the marketplace settings or enable **Auto Refresh**. |
| [Kimi Code](https://moonshotai.github.io/kimi-code/en/customization/plugins.html) | `/plugins install https://github.com/kentozzh/dev-research-skills/tree/main` | Repeat the install command in Kimi, then run `/reload`. |
| [OpenCode 2.x](https://opencode.ai/docs/plugins/) | `opencode plugin add github:kentozzh/dev-research-skills` | `opencode plugin update` (updates configured plugins) |
| [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/packages.md) | `pi install git:github.com/kentozzh/dev-research-skills` | `pi update --extension git:github.com/kentozzh/dev-research-skills` |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/extension/introduction/) | `qwen extensions install https://github.com/kentozzh/dev-research-skills.git --ref main`. Select `dev-research-skill` if prompted. | `qwen extensions update dev-research-skill` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/boot/app-boot) | `dsh plugin --profile headless add github:kentozzh/dev-research-skills#main` | `dsh plugin --profile headless update dev-research-skill` |

**OpenCode 1.x** reads the project's `opencode.json`. Append `"dev-research-skill@git+https://github.com/kentozzh/dev-research-skills.git#main"` to its `plugin` array and restart. If your version caches the resolved Git revision, reinstall this plugin to refresh it.

**DeepSeek Harness** needs `pnpm` for both commands. Replace `headless` with the profile you actually launch, such as `web`. Kimi namespaces plugin skills, for example `/skill:dev-research-skill:tool-finding`.

## Install a ZIP in one project

For a project-local install or update from the **latest release**, you can also use the GitHub CLI from the project root. This Cursor example works for any host by substituting its filename from the table. It writes or replaces the downloaded ZIP in the current directory and extracts the skills.

```sh
gh release download --repo kentozzh/dev-research-skills --pattern cursor.zip --clobber && python -m zipfile -e cursor.zip .
```

To download and extract manually, follow these steps.

1. Download the ZIP for your coding agent below. Each ZIP contains all four skills. The bundled finder scripts require Python 3.11 or later.
2. Extract the ZIP directly into **the root of the project where you use the agent**. Keep the hidden directory from the archive. For Claude Code, for example, you should see `your-project/.claude/skills/tool-finding/SKILL.md`.
3. Open a fresh agent session in that project and try the short-drama prompt above.

| Host and official guide | Download ZIP | Directory in your project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | [codex.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/codex.zip) | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | [claude-code.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/claude-code.zip) | `.claude/skills/` |
| [Cursor](https://cursor.com/docs/skills) | [cursor.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/cursor.zip) | `.cursor/skills/` |
| [Kimi Code](https://moonshotai.github.io/kimi-code/en/customization/skills#skill-locations) | [kimi-code.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/kimi-code.zip) | `.kimi-code/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | [opencode.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/opencode.zip) | `.opencode/skills/` |
| [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) | [pi.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/pi.zip) | `.pi/skills/` |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | [qwen-code.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/qwen-code.zip) | `.qwen/skills/` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | [deepseek-harness.zip](https://github.com/kentozzh/dev-research-skills/releases/latest/download/deepseek-harness.zip) | `.dsh/skills/` |

**Kimi Code:** Extract the ZIP into your Git project root and start `kimi` there. In the new session, try `/skill:using-dev-research`.

The v1.1.1 ZIP was tested in a fresh Kimi Code 2.6.3 session on Windows. Earlier checks covered skill invocation in OpenCode, Pi, Qwen Code, and DeepSeek Harness, and skill discovery in Codex and Claude Code. Cursor session verification is pending. [v1.1.1 release notes](https://github.com/kentozzh/dev-research-skills/releases/tag/v1.1.1) · [v1.1.0 host checks](docs/v1.1.0-host-checks.md)

## Included skills

`using-dev-research` chooses the specialists that can inform the decision at hand. When both a paper and an existing implementation could change the plan, it uses both routes. The agent brings the findings back to the design discussion with sources, tradeoffs, and what still needs testing. In v1.3.0, all three specialists use the language you request or, by default, the language of your conversation. Original titles and quotations stay in their source language. The offline Markdown renderer supports English and Simplified Chinese. See [report language settings](docs/contracts.md#report-language).

| Skill | When to use it |
| --- | --- |
| `using-dev-research` | Your goal is clear and you need to decide which design questions deserve outside research. |
| `tool-finding` | You need a library, component, or project to adopt or study. |
| `skill-finding` | You want an agent skill that fits a particular host and workflow. |
| `paper-finding` | You want experimental evidence for a method or architecture and need to understand its limits. |

If you already know which specialist you want, you can select it explicitly. For example, in Codex use `$dev-research-skill:tool-finding`.

## Build from source

Run these PowerShell commands from the repository root to build the Claude Code package. For another agent, set `$agent` to its ZIP filename without `.zip`. Omitting `--host` selects Codex.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/build_plugin.py --output dist
$agent = "claude-code"
python scripts/build_project_skills.py --host $agent --output "dist/$agent.zip"
python -m zipfile -e "dist/$agent.zip" "C:\path\to\target-project"
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`, then use the same Python commands with your host value and target path.

## Other installation options

**Codex plugin.** Copy the complete `dist/dev-research-skill/` directory to `plugins/dev-research-skill/` in the target Git project. Register it in `.agents/plugins/marketplace.json`. For an existing marketplace, append the plugin entry to its `plugins` array and keep its name.

```json
{
  "name": "local-repo",
  "plugins": [
    {
      "name": "dev-research-skill",
      "source": { "source": "local", "path": "./plugins/dev-research-skill" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Productivity"
    }
  ]
}
```

Restart Codex, install the plugin from the project's local marketplace in **Plugins**, then select a skill in a new chat.

**Standalone specialist.** To install just one finder in a host that supports skill directories, build and validate the three standalone bundles:

```powershell
.\.venv\Scripts\python.exe scripts/build_skills.py --output dist
.\.venv\Scripts\python.exe scripts/validate_skills.py dist
```

Copy the entire generated `dist/<skill-name>/` directory into your host's skills directory. Its `scripts/finder.py` entry point runs with Python 3.11+ and the standard library.

## How a recommendation is produced

The agent records your constraints, reads sources, and cites evidence for its assessments. The Python core stores the observations separately, checks them against the request, and ranks eligible candidates. Research is read-only. A report distinguishes missing evidence, conflicting observations, and provider failures.

For an offline run, save this as a UTF-8 `request.json`:

```json
{
  "skill": "tool-finding",
  "raw_request": "Find a shot detector for the short-drama editor",
  "hard_constraints": { "timestamps": "Return the start and end time of each shot" }
}
```

```powershell
.\.venv\Scripts\python.exe -m finder_core prepare --request request.json --run-dir .runs/shots
.\.venv\Scripts\python.exe -m finder_core rank --run-dir .runs/shots
.\.venv\Scripts\python.exe -m finder_core report --run-dir .runs/shots --format markdown
```

This example starts with an empty candidate pool. To rank your own candidates, run `import` with an observation batch and `assess` with assessments before `rank`. Use `discover` and `enrich` when you need online sources. See the [data contracts](docs/contracts.md) and [paper provider guide](docs/paper-providers.md) for input formats and source coverage.

## Sources and limitations

GitHub, arXiv, OpenAlex, and Semantic Scholar have different coverage and quotas. When available, the tools read `GITHUB_TOKEN`, `OPENALEX_API_KEY`, and `SEMANTIC_SCHOLAR_API_KEY` from the process environment. Keep credentials out of request files. Anonymous GitHub discovery has a smaller request budget and falls back to repository discovery and file inspection.

The bundled venue data covers selected conferences and editions. Citation counts retain their provider labels, and claims about experiments require evidence from the paper. Run snapshots are written under the directory passed to `--run-dir`; reports go to standard output unless you supply `--output`.
