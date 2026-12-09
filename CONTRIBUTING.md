# Contributing

## The rule

A skill here tells an agent **which page to read**, not what the page says. The documentation at `docs.gcore.com` is the source of truth; if it is wrong or missing, fix it there.

## Product references

Each product has a folder, `skills/gcore/references/<product>/`, with five files:

| File | Holds |
| --- | --- |
| `README.md` | When to choose the product, when a neighbour fits better, where to start. |
| `api.md` | Where the API reference is and which parts matter for which task. |
| `configuration.md` | Terraform resources and the order they depend on each other; decisions to make before creating anything. |
| `patterns.md` | Common setups: what the user wants, what to combine, which page to read. |
| `gotchas.md` | A table. Left: the symptom an agent sees or the decision it faces. Right: the constraint, what to do, and a link to the page that states it. |

Add a gotcha when an agent got something wrong that the docs already explain. That one line is the most useful thing a product owner can add. If the docs do not explain it, fix the docs first, then link.

Do not add:

- copied documentation, parameter lists, limits or prices;
- code blocks (link to the page that holds the example);
- a statement without a link to the page that backs it;
- anything that is not public.

Link docs pages in their Markdown form (`https://docs.gcore.com/<path>.md`) and Terraform pages on `raw.githubusercontent.com`, so every agent receives Markdown and not an HTML page.

## Limits

`scripts/validate.py` enforces them for `gcore`, `gcore-cloud`, `gcore-cdn` and `gcore-dns`:

| Check | Limit |
| --- | --- |
| `SKILL.md` | 8,000 bytes; 16,000 for `gcore`, which holds the need map |
| Each reference file | 2,500 bytes; 4,000 for `gotchas.md` |
| Files per product | all five present |
| Fenced code blocks | none |
| Local links and `#anchors` | must resolve |
| `docs.gcore.com` links | Markdown form, ending in `.md` |
| Manifests and frontmatter | fields that agents need to find the plugin and its skills |
| External links (`--links`) | must return 200 |

Run before opening a pull request (needs `pip install pyyaml`):

```bash
python3 scripts/validate.py --links
```

## Adding a product

1. Create `skills/gcore/references/<product>/` with the five files, starting from an existing product.
2. Add rows to the need table in `skills/gcore/SKILL.md`: one per distinct task, phrased as what the user wants to do, each with the condition that decides for this product.
3. Add yourself or your team for that folder in `CODEOWNERS`.

## Adding a skill

Add a skill of its own only for a procedure with steps, such as a migration or a deployment. Keep a procedure tool-neutral: give the order and the guide for each step, and leave Terraform resources to the product's `configuration.md`. A product that needs only pointers to its docs belongs in the `gcore` references. Skills live flat under `skills/`; prefix the name with the product, such as `gcore-cdn` or `gcore-dns`.
