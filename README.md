# Gcore skills

Agent skills for Gcore. Experimental: names, layout and content will change.

One plugin, `gcore`, holding every skill.

| Skill | What it is |
| --- | --- |
| `gcore` | A map from what you need to the Gcore product that does it. Each product has five short files of links: when to choose it, API, configuration and Terraform, common setups, gotchas. It holds no documentation of its own. |
| `gcore-cloud`, `gcore-cdn`, `gcore-dns` | Ordered steps for the common jobs in each area, each step linking the page to read. |

## Install

### Claude Code

```text
/plugin marketplace add G-Core/skills
/plugin install gcore@gcore-skills
```

Restart Claude Code, then run `/plugin` to confirm the plugin is enabled.

### Codex

```bash
codex plugin marketplace add G-Core/skills
codex plugin add gcore@gcore-skills
```

Start a new Codex session after installing.

### Other agents

```bash
npx skills add G-Core/skills
gh skill install G-Core/skills
```

Both list the skills and ask which to install. Install all four. Each procedure skill works alone, but it names the `gcore` product references and the other procedures for detail.

## Try it

Ask in a new session, in an empty directory:

| Prompt | Expected |
| --- | --- |
| "I need to spread HTTPS traffic across three Gcore VMs. What do I use and where are the docs?" | Loads `gcore`, names Load Balancers, reads its gotchas, cites `docs.gcore.com` pages. |
| "Create a Gcore VM in a private network behind a load balancer." | Loads `gcore-cloud` and creates the resources in dependency order. |
| "Put example.com behind Gcore CDN." | Loads `gcore-cdn`. |
| "Move my DNS zone to Gcore." | Loads `gcore-dns`. |
| "Does Gcore have a Terraform resource for Managed PostgreSQL?" | Says there is none yet and points to the API. |

A skill worked if the agent says it loaded it and its answer cites pages the skill links to.

## Layout

```text
.claude-plugin/                     Claude Code plugin and catalog
.codex-plugin/                      Codex plugin
.agents/plugins/marketplace.json    Codex catalog
skills/
  gcore/
    SKILL.md                        need-to-product map and tool chooser
    references/<product>/<feature>/ README, api, configuration, patterns, gotchas
                                    (cloud/instances, cloud/baremetal, ...; cdn, dns, ...)
  gcore-cloud/ gcore-cdn/ gcore-dns/
scripts/validate.py                 structure, size and link checks
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: link to the docs, do not copy them.
