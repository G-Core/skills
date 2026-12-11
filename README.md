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
                                    (cloud/instances, cloud/managed-kubernetes, ...; cdn, dns, ...)
  gcore-cloud/ gcore-cdn/ gcore-dns/
scripts/validate.py                 structure, size and link checks
```

## Contributing

Link to the docs; do not copy them.

Name reference folders after the API reference paths, using lowercase letters, digits and hyphens.
Use the API reference sources in the `product-documentation` repository:
`api-reference/overview.mdx`, `api-reference/cloud.mdx`, and the OpenAPI sources linked from `docs.json`.
For example, `/api-reference/iam` maps to `references/iam/`, and
`/api-reference/cloud/managed-kubernetes` maps to `references/cloud/managed-kubernetes/`.
Use `cloud/instances` and `cloud/networks`, matching the API groups.
Use these product-name exceptions to the API reference paths:

| Reference folder | API reference path |
| --- | --- |
| `cloud/container-registry` | `cloud/registry` |
| `object-storage` | `storage` |
| `cloud/managed-logging` | `cloud/logging` |

The combined GPU reference uses `cloud/gpu`, matching the GPU section of the Cloud API overview.
Keep SDK identifiers and endpoint details in `api.md`.
