# /// script
# requires-python = ">=3.11"
# dependencies = ["ruamel.yaml>=0.18,<0.20"]
# ///
"""Move one concept to Projects and prepare both forms of its old URL for a 301."""
import argparse
from datetime import date
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / ".do/app.yaml"


def graduate(slug, year):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise SystemExit("Use a lowercase slug, e.g. make graduate SLUG=desk-camera")
    if not re.fullmatch(r"[1-9][0-9]{3}", year):
        raise SystemExit("YEAR must be a four-digit year.")

    old = f"/concepts/{slug}/"
    new = f"/projects/{slug}/"
    source = ROOT / f"content/concepts/{slug}.md"
    target = ROOT / f"content/projects/{slug}.md"
    if not source.is_file() or source.is_symlink():
        raise SystemExit(f"Expected a concept file at {source}")
    if target.exists() or target.with_suffix("").exists():
        raise SystemExit(f"A project already exists at {new}")

    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.width = 10000
    yaml.indent(mapping=2, sequence=4, offset=2)
    parts = re.split(r"^---[ \t]*\n", source.read_text(), maxsplit=2, flags=re.M)
    if len(parts) != 3 or parts[0]:
        raise SystemExit("Expected YAML front matter delimited by --- lines.")
    page = yaml.load(parts[1])
    if not isinstance(page.get("concept"), dict) or any(k in page for k in ("project", "url", "slug")):
        raise SystemExit("Expected a concept with no project or custom URL.")
    project = page.pop("concept")
    # A built project's card shows its poster, not the concept's blueprint.
    project.pop("blueprint", None)
    project.insert(0, "year", int(year))
    page["project"] = project
    aliases = page.setdefault("aliases", [])
    if not isinstance(aliases, list):
        raise SystemExit("Expected aliases to be a list.")
    if old not in aliases:
        aliases.append(old)
    front = StringIO()
    yaml.dump(page, front)

    spec = yaml.load(SPEC)
    rules = spec["ingress"]["rules"]
    paths = (old, old.rstrip("/"))
    for rule in rules:
        match = rule.get("match", {}).get("path", {})
        if any(match.get(key) in paths for key in ("exact", "prefix")):
            raise SystemExit(f"An ingress rule already handles {old}")
    rules[:0] = [
        {"match": {"path": {"exact": path}}, "redirect": {"uri": new, "redirect_code": 301}}
        for path in paths
    ]

    with TemporaryDirectory(dir=SPEC.parent) as staging:
        updated = Path(staging) / SPEC.name
        yaml.dump(spec, updated)
        with target.open("x") as output:
            output.write(f"---\n{front.getvalue()}---\n{parts[2]}")
        updated.replace(SPEC)
        source.unlink()
    print(f"Moved {old} to {new}. Review the article and .do/app.yaml before deployment.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("year", nargs="?")
    args = parser.parse_args()
    graduate(args.slug, args.year or str(date.today().year))
