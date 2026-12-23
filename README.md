# Data Director skills

Agent Skills and MCP servers for research data stewardship, as one package that works in Claude Code,
Codex, Antigravity and OpenCode. They are the same building blocks that
[Data Director](https://github.com/data-director-agent/data-director)'s agents use, and you do not
need Data Director to use them.

This is an early version. It offers lookups and guidance, not legal advice. It does not include the
policy and grounding checks that Data Director applies to its own agents' answers.

## What is in it

**Skills**

| Skill | What it helps with |
|---|---|
| [`deposit-check`](skills/deposit-check/SKILL.md) | Checking a folder of data before you deposit or share it: what to fix, what you need to decide and what was not checked |
| [`licence-choice`](skills/licence-choice/SKILL.md) | Choosing a licence for a research dataset: what is required, who holds the rights, what reuse to allow |

**MCP servers.** None needs an account or key to start.

| Server | What it does | What it contacts |
|---|---|---|
| `spdx` | Looks up a licence in the SPDX licence list | Nothing |
| `subjects` | Lists the ANZSRC and OECD fields of research | Nothing |
| `doaj` | Reads an open access journal's licence and deposit terms | DOAJ |
| `fairsharing` | Reads a FAIRsharing record. Searching also needs a free FAIRsharing account | FAIRsharing |
| `datacite` | Looks up a DOI registered with DataCite | DataCite |
| `orcid` | Looks up an ORCID iD | ORCID |
| `ror` | Looks up or searches for a research organisation | ROR |
| `artefact-checks` | Checks a published dataset or a folder on your computer for the basics of reuse. The folder is not uploaded | The host of a published dataset |

Your agent sends a server only what it looks up. What the server answers goes to the model you use.

## Installing it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git. uv downloads and runs
the servers, which takes about 100 MB. The first start is slower while it does. If a server times out,
start your tool again.

**Claude Code**

```sh
claude plugin marketplace add data-director-agent/skills
claude plugin install data-director@data-director
```

**Codex**

```sh
codex plugin marketplace add data-director-agent/skills
codex plugin add data-director@data-director
```

**Antigravity**

```sh
agy plugin install https://github.com/data-director-agent/skills
```

**OpenCode** has two steps, since it does not read this package format:

1. Install the Skills: `npx skills add data-director-agent/skills -g -a opencode`
2. Copy the servers you want from [`opencode/opencode.json`](opencode/opencode.json) into your own
   `opencode.json`.

**Another harness.** One that reads [Agent Plugins](https://agent-plugins.org/specification) can
install this repository as it is. Otherwise, `npx skills add data-director-agent/skills` installs the
Skills, and [`mcp.json`](mcp.json) has each server's command.

### What has been tested

| Harness | Version | Result |
|---|---|---|
| Claude Code | 2.1.357 | Installed; Skill and all servers listed, servers started |
| Codex | 0.180.0 | Installed; Skill and all servers listed, servers not started |
| OpenCode | 1.19.6 | Skill installed; all servers connected |
| Antigravity | | Not tested; follows its documentation |

Version 0.1.0 was installed for these. CI starts every server as `mcp.json` has it, and installs the
package in Claude Code and Codex.

The Skills' advice has had little testing with a model. `licence-choice` asked suitable opening questions
in Claude Code; what it advises after the answers has not been checked. `deposit-check` has not been run
with a model. Its steps were compared with two of the synthetic datasets in
[sample-data](https://github.com/data-director-agent/sample-data).

## Optional servers

These are left out because they need something set up first. Add them to your harness's own MCP settings.

| Server | Needs |
|---|---|
| [`data-director-mcp-opf`](https://github.com/data-director-agent/data-director/tree/main/mcp-opf): funders' and publishers' open access policies | A free Open Policy Finder API key |
| [`data-director-mcp-fdd`](https://github.com/data-director-agent/data-director/tree/main/mcp-fdd): how sustainable a file format is | A local build of the format descriptions |

## Changing it

- `mcp.json` is the one list of servers. After changing it, run `python scripts/check.py --write` to
  update OpenCode's copy. Each server is pinned.
- The servers are not on PyPI yet, so each runs from Data Director's source at one full commit. Once a
  server is published, change its arguments to the exact version, such as
  `["data-director-mcp-spdx@0.1.0a1", "stdio"]`.
- Keep `version` the same in `plugin.json` and `.claude-plugin/plugin.json`, and raise it for each release.
- A Skill holds `SKILL.md` and text files in `references/`, with no scripts, so that Data Director's
  agents can load the same Skill. Use only the front matter fields of the
  [Agent Skills](https://agentskills.io) format.
- Check your work with `python scripts/check.py` and `python -m unittest discover -s scripts`.
- `python scripts/smoke_servers.py` starts every server. CI runs it when `mcp.json` changes, and weekly.

The manifests name version 1.0.0 of the Agent Plugins format, because Codex 0.180.0 refuses 1.1.0.

## Licence

[MIT](LICENSE). The servers have their own licences and data sources, described in their READMEs.
