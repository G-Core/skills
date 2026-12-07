#!/usr/bin/env python3
"""Validate skills in this repository.

    python3 scripts/validate.py            # structure, sizes, local links
    python3 scripts/validate.py --links    # also fetch every external link

Size and code-block limits apply only to the skills listed in STRICT: the ones
written as link tables. Copied skills are checked for structure only.
"""
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STRICT = {"gcore", "gcore-cloud", "gcore-cdn", "gcore-dns"}
MAX_SKILL_BYTES = 8_000
MAX_ROUTER_BYTES = 16_000  # skills/gcore/SKILL.md holds the need-to-product map
MAX_REFERENCE_BYTES = 2_500
REFERENCE_FILES = {"README.md", "api.md", "configuration.md", "patterns.md", "gotchas.md"}
MAX_DESCRIPTION = 1024

errors = []


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields, key = {}, None
    for line in m.group(1).splitlines():
        kv = re.match(r"([A-Za-z-]+):\s*(.*)", line)
        if kv:
            key = kv.group(1)
            fields[key] = kv.group(2).strip()
        elif key and line.startswith(" "):
            fields[key] += " " + line.strip()
    return fields


def check_manifests():
    for rel in (".claude-plugin/marketplace.json", ".claude-plugin/plugin.json",
                ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json"):
        path = ROOT / rel
        try:
            json.loads(path.read_text())
        except (OSError, ValueError) as e:
            err(path, f"cannot read: {e}")


def check_skills():
    urls = {}
    for skill in sorted(ROOT.glob("skills/*/SKILL.md")):
        plugin = skill.parent.name
        text = skill.read_text()
        fm = frontmatter(text)
        if fm is None:
            err(skill, "no YAML frontmatter")
            continue
        name = fm.get("name", "")
        if not name and plugin not in STRICT:
            name = skill.parent.name  # copied skills may rely on the directory name
        if name != skill.parent.name:
            err(skill, f"name {name!r} does not match directory {skill.parent.name!r}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            err(skill, f"name {name!r} must be lowercase letters, digits and hyphens, at most 64 characters")
        raw = fm.get("description", "")
        if ": " in raw and not raw.startswith(('"', "'", ">", "|")):
            err(skill, "description contains ': ' without quotes, which is invalid YAML")
        desc = raw.lstrip(">|-").strip()
        if not desc:
            err(skill, "missing description")
        elif len(desc) > MAX_DESCRIPTION:
            err(skill, f"description is {len(desc)} characters, limit {MAX_DESCRIPTION}")
        if plugin not in STRICT:
            continue
        for product in sorted((skill.parent / "references").glob("*")):
            if not product.is_dir():
                continue
            missing = REFERENCE_FILES - {f.name for f in product.iterdir()}
            if missing:
                err(product, f"missing {', '.join(sorted(missing))}")
        for md in sorted(skill.parent.rglob("*.md")):
            body = md.read_text()
            limit = MAX_REFERENCE_BYTES
            if md == skill:
                limit = MAX_ROUTER_BYTES if plugin == "gcore" else MAX_SKILL_BYTES
            if len(body.encode()) > limit:
                err(md, f"{len(body.encode())} bytes, limit {limit}. Link to the docs instead of copying them")
            if md.name == "gotchas.md" and "No gotchas confirmed" not in body:
                if "| Symptom or decision |" not in body or any(l.startswith("- ") for l in body.splitlines()):
                    err(md, "gotchas must be a table keyed by 'Symptom or decision', not a bullet list")
            if "```" in body:
                err(md, "fenced code block. Link to the docs page that holds the example")
            for target in re.findall(r"\]\(([^)\s]+)\)", body):
                if target.startswith("http"):
                    urls.setdefault(target.split("#")[0], md)
                elif not (md.parent / target.split("#")[0]).exists():
                    err(md, f"broken local link {target}")
    return urls


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "skills-link-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status
    except Exception as e:  # noqa: BLE001 - report any failure as a broken link
        return getattr(e, "code", None) or str(e)


def main():
    check_manifests()
    urls = check_skills()
    if "--links" in sys.argv:
        with ThreadPoolExecutor(8) as pool:
            for url, status in zip(urls, pool.map(fetch, urls)):
                if status != 200:
                    err(urls[url], f"{url} -> {status}")
    for e in errors:
        print(f"ERROR {e}")
    checked = f", {len(urls)} external links" if "--links" in sys.argv else ""
    print(f"{len(errors)} error(s){checked}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
