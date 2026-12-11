# Gcore Skills

[Agent Skills][agent-skills] for building on Gcore.

## Installing

### Codex

```sh
codex plugin marketplace add G-Core/skills
codex plugin add gcore@gcore
```

### Claude Code

```text
/plugin marketplace add G-Core/skills
/plugin install gcore@gcore
```

### VS Code / GitHub Copilot

Run **Chat: Install Plugin from Source** in the Command Palette and enter `https://github.com/G-Core/skills`.

### GitHub Copilot CLI

```sh
copilot plugin marketplace add G-Core/skills
copilot plugin install gcore@gcore
```

### Cursor

Open **Customize**, import `https://github.com/G-Core/skills` with **From GitHub Repository**, then install the `gcore` plugin.

Team admins can add the same URL as a team marketplace in **Dashboard > Plugins & MCPs**.

### npx skills

```sh
npx skills add https://github.com/G-Core/skills
```

### GitHub CLI

```sh
gh skill install G-Core/skills
```

### Clone / Copy

```sh
git clone https://github.com/G-Core/skills.git
```

Copy `skills/gcore/`, including `references/`, into your agent's skill directory:

| Agent | User skill directory | Docs |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | [docs](https://code.claude.com/docs/en/skills) |
| Cursor | `~/.cursor/skills/` | [docs](https://cursor.com/docs/context/skills) |
| OpenCode | `~/.config/opencode/skills/` | [docs](https://opencode.ai/docs/skills/) |
| OpenAI Codex | `~/.agents/skills/` | [docs](https://developers.openai.com/codex/skills/) |
| GitHub Copilot | `~/.copilot/skills/` | [docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) |

## Skills

| Skill | Useful for |
| --- | --- |
| [gcore](skills/gcore/SKILL.md) | Choose a Gcore product and find its guides, API reference and Terraform resources |

## MCP Server

Gcore's [MCP server][gcore-mcp-server] runs locally: your agent starts it with `uvx`,
and it calls the Gcore API with your API key.

| Server | Purpose |
| --- | --- |
| [gcore][gcore-mcp-server] | Manage Gcore resources (Cloud, CDN, DNS, WAAP, Storage, Streaming, FastEdge, IAM, Security) through the Gcore API |

You need [`uv`][uv] and a [Gcore API key][gcore-api-key].
For example, in Claude Code:

```sh
claude mcp add gcore -s user -e 'GCORE_API_KEY=${GCORE_API_KEY}' \
  -- uvx --from "gcore-mcp-server@git+https://github.com/G-Core/gcore-mcp-server.git" gcore-mcp-server
```

For other agents, see the server's [Quickstart][gcore-mcp-quickstart].

[agent-skills]: https://agentskills.io
[gcore-mcp-server]: https://github.com/G-Core/gcore-mcp-server
[gcore-mcp-quickstart]: https://github.com/G-Core/gcore-mcp-server#quickstart
[uv]: https://docs.astral.sh/uv/getting-started/installation/
[gcore-api-key]: https://docs.gcore.com/account-settings/api-tokens#create-an-api-token
