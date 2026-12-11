#!/usr/bin/env python3
"""Validate skills in this repository.

    python3 scripts/validate.py            # structure, sizes, local links
    python3 scripts/validate.py --links    # also fetch every external link

Size and code-block limits apply only to the skills listed in STRICT: the ones
written as link tables. Copied skills are checked for structure only.

Needs PyYAML: pip install pyyaml
"""
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STRICT = {"gcore", "gcore-cloud", "gcore-cdn", "gcore-dns"}
MAX_SKILL_BYTES = 8_000
MAX_ROUTER_BYTES = 16_000  # skills/gcore/SKILL.md holds the need-to-product map
MAX_REFERENCE_BYTES = 2_500
MAX_GOTCHAS_BYTES = 4_000  # one short row per real failure; the file users gain most from
REFERENCE_FILES = {"README.md", "api.md", "configuration.md", "patterns.md", "gotchas.md"}
MAX_DESCRIPTION = 1024

errors = []


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def frontmatter(text):
    """Return the frontmatter as a dict, None if absent, or an error string."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    try:
        fields = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return f"invalid YAML frontmatter: {' '.join(str(e).split())}"
    return fields if isinstance(fields, dict) else "frontmatter is not a mapping"


def slug(heading):
    """Anchor GitHub gives a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path):
    return {slug(h) for h in re.findall(r"^#+\s+(.+?)\s*$", path.read_text(), re.M)}


def load_json(rel):
    path = ROOT / rel
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError) as e:
        err(path, f"cannot read: {e}")
        return path, {}
    if not isinstance(data, dict):
        err(path, "must be a JSON object")
        return path, {}
    return path, data


def need(path, data, *keys):
    for key in keys:
        if not isinstance(data.get(key), str) or not data[key].strip():
            err(path, f"missing {key!r}")


def check_manifests():
    """Fields each agent needs to discover the plugin and its skills."""
    names = set()
    for rel in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"):
        path, data = load_json(rel)
        need(path, data, "name", "version", "description")
        names.add(data.get("name"))
    skills = data.get("skills")  # Codex has no default skills directory
    if not isinstance(skills, str) or not list((ROOT / skills).glob("*/SKILL.md")):
        err(path, f"'skills' {skills!r} must be a directory that holds skills")
    # The Codex manifest format requires author.name and an interface object
    if not (isinstance(data.get("author"), dict) and str(data["author"].get("name") or "").strip()):
        err(path, "missing 'author.name'")
    interface = data.get("interface")
    if not isinstance(interface, dict):
        err(path, "missing 'interface'")
    else:
        need(path, interface, "displayName", "shortDescription", "longDescription", "developerName", "category")
        if not isinstance(interface.get("capabilities"), list):
            err(path, "'interface.capabilities' must be a list; use [] if there are none")
    # A Codex local source is a "./" path string or an object with a "path"
    for rel, where in ((".claude-plugin/marketplace.json", lambda s: s),
                       (".cursor-plugin/marketplace.json", lambda s: s),
                       (".agents/plugins/marketplace.json", lambda s: s if isinstance(s, str) else (s or {}).get("path"))):
        path, data = load_json(rel)
        need(path, data, "name")
        claude = rel.startswith(".claude-plugin/")
        # Claude Code rejects a marketplace without owner.name
        if claude and not (isinstance(data.get("owner"), dict) and str(data["owner"].get("name") or "").strip()):
            err(path, "missing 'owner.name'")
        plugins = data.get("plugins")
        if not isinstance(plugins, list) or not plugins:
            err(path, "'plugins' must list at least one plugin")
            continue
        for plugin in plugins:
            if not isinstance(plugin, dict):
                err(path, "each plugin must be an object")
                continue
            need(path, plugin, "name")
            names.add(plugin.get("name"))
            # Codex requires policy.installation, policy.authentication and category on each entry
            if rel.startswith(".agents/"):
                need(path, plugin, "category")
                policy = plugin.get("policy") if isinstance(plugin.get("policy"), dict) else {}
                for key in ("installation", "authentication"):
                    if not str(policy.get(key) or "").strip():
                        err(path, f"missing 'policy.{key}'")
            try:
                source = where(plugin.get("source"))
            except AttributeError:
                source = None
            if not isinstance(source, str) or not (ROOT / source).is_dir():
                err(path, f"plugin source {plugin.get('source')!r} is not a directory in this repository")
            # Claude Code and Codex resolve a relative source only when it starts with ./
            elif source != "." and not source.startswith("./"):
                err(path, f"plugin source {source!r} must start with './'")
    if len(names) > 1:
        err(ROOT / ".claude-plugin/plugin.json", f"plugin name differs between manifests: {sorted(map(str, names))}")


def check_skills():
    urls = {}
    for required in sorted(STRICT):
        if not (ROOT / "skills" / required / "SKILL.md").is_file():
            err(ROOT / "skills", f"skill {required!r} is missing")
    for skill in sorted(ROOT.glob("skills/*/SKILL.md")):
        plugin = skill.parent.name
        text = skill.read_text()
        fm = frontmatter(text)
        if not isinstance(fm, dict):
            err(skill, fm or "no YAML frontmatter")
            continue
        name = fm.get("name") or ""
        if not name and plugin not in STRICT:
            name = skill.parent.name  # copied skills may rely on the directory name
        if name != skill.parent.name:
            err(skill, f"name {name!r} does not match directory {skill.parent.name!r}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            err(skill, f"name {name!r} must be lowercase letters, digits and hyphens, at most 64 characters")
        if not isinstance(name, str):
            err(skill, "name must be a string")
            continue
        desc = fm.get("description")
        if not isinstance(desc, str) or not desc.strip():
            err(skill, "missing description, or it is not a string")
        elif len(desc) > MAX_DESCRIPTION:
            err(skill, f"description is {len(desc)} characters, limit {MAX_DESCRIPTION}")
        if plugin not in STRICT:
            continue
        # references/<product>/ holds the five files itself, or one folder per feature that does
        for product in sorted((skill.parent / "references").glob("*")):
            if not product.is_dir():
                continue
            features = sorted(d for d in product.iterdir() if d.is_dir())
            if features and any(f.is_file() for f in product.iterdir()):
                err(product, "holds both files and feature folders; use one or the other")
            # name folders after the Stainless resource keys in stlc-config, in kebab-case
            # (cloud.load_balancers -> cloud/load-balancers); a product that spans several
            # resources keeps one folder named after its main resource (cloud/networks)
            for folder in features or [product]:
                if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name):
                    err(folder, "folder name must be the Stainless resource key in kebab-case: lowercase letters, digits and hyphens")
                if any(d.is_dir() for d in folder.iterdir()):
                    err(folder, "references nest two levels at most: <product>/<feature>")
                missing = REFERENCE_FILES - {f.name for f in folder.iterdir()}
                if missing:
                    err(folder, f"missing {', '.join(sorted(missing))}")
        for md in sorted(skill.parent.rglob("*.md")):
            body = md.read_text()
            limit = MAX_GOTCHAS_BYTES if md.name == "gotchas.md" else MAX_REFERENCE_BYTES
            if md == skill:
                limit = MAX_ROUTER_BYTES if plugin == "gcore" else MAX_SKILL_BYTES
            if len(body.encode()) > limit:
                err(md, f"{len(body.encode())} bytes, limit {limit}. Link to the docs instead of copying them")
            if md.name == "gotchas.md" and "No gotchas confirmed" not in body:
                if "| Symptom or decision |" not in body or any(l.startswith("- ") for l in body.splitlines()):
                    err(md, "gotchas must be a table keyed by 'Symptom or decision', not a bullet list")
            if re.search(r"^\s*(```|~~~)", body, re.M):
                err(md, "fenced code block. Link to the docs page that holds the example")
            for target in re.findall(r"\]\(([^)\s]+)\)", body):
                link, _, fragment = target.partition("#")
                if re.match(r"https?://", target):
                    urls.setdefault(link, md)
                    if link.startswith("https://docs.gcore.com/") and not link.endswith((".md", ".txt")):
                        err(md, f"{link} is not the Markdown form of the page; add .md")
                    continue
                dest = (md.parent / link) if link else md
                if not dest.exists():
                    err(md, f"broken local link {target}")
                elif fragment and dest.is_file() and fragment not in anchors(dest):
                    err(md, f"broken anchor {target}")
    return urls


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "skills-link-check"})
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
