#!/usr/bin/env python3
"""Validate the Human Taxonomy source data and generate the distribution files.

Source of truth:  data/categories/*.yml, data/reserved.yml, data/VERSION
Generated files:  dist/en/taxonomy.json, taxonomy.txt, codes.csv, categories.txt

Usage:
    python scripts/build.py           validate, then write dist/
    python scripts/build.py --check   validate and fail if dist/ is out of date (used in CI)
"""
import csv
import io
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DIST = ROOT / "dist" / "en"

CODE_RE = re.compile(r"^(\d{1,2})([A-Z]|([A-Z])\3)$")  # 1A, 11B, 11BB
SEEDS_PER_CODE = 10


class ValidationError(Exception):
    pass


def load():
    version = (DATA / "VERSION").read_text().strip()
    reserved = yaml.safe_load((DATA / "reserved.yml").read_text())["reserved"] or []
    categories = []
    for path in sorted(DATA.glob("categories/*.yml")):
        cat = yaml.safe_load(path.read_text())
        cat["_file"] = path.name
        categories.append(cat)
    categories.sort(key=lambda c: c["id"])
    return version, reserved, categories


def validate(reserved, categories):
    errors = []
    seen_codes, seen_seeds, seen_ids = {}, {}, set()
    for cat in categories:
        where = cat["_file"]
        for key in ("id", "name", "description", "codes"):
            if key not in cat:
                errors.append(f"{where}: missing '{key}'")
        if cat["id"] in seen_ids:
            errors.append(f"{where}: duplicate category id {cat['id']}")
        seen_ids.add(cat["id"])
        for item in cat.get("codes", []):
            code = str(item.get("code", ""))
            ref = f"{where} {code}"
            m = CODE_RE.match(code)
            if not m:
                errors.append(f"{ref}: code must look like 1A, 11B or 11BB")
            elif int(m.group(1)) != cat["id"]:
                errors.append(f"{ref}: code prefix does not match category {cat['id']}")
            if code in seen_codes:
                errors.append(f"{ref}: duplicate code (also in {seen_codes[code]})")
            seen_codes[code] = where
            if code in {r["code"] for r in reserved}:
                errors.append(f"{ref}: code is reserved and cannot be assigned")
            for key in ("name", "definition", "seeds"):
                if not item.get(key):
                    errors.append(f"{ref}: missing '{key}'")
            seeds = item.get("seeds", [])
            if len(seeds) != SEEDS_PER_CODE:
                errors.append(f"{ref}: needs exactly {SEEDS_PER_CODE} seeds, has {len(seeds)}")
            if len(set(seeds)) != len(seeds):
                errors.append(f"{ref}: repeated seed")
            for s in seeds:
                if s != s.lower() or s != s.strip():
                    errors.append(f"{ref}: seed '{s}' must be lowercase with no extra spaces")
                if s in seen_seeds and seen_seeds[s] != code:
                    errors.append(f"{ref}: seed '{s}' is already used by {seen_seeds[s]}")
                seen_seeds[s] = code
    if errors:
        raise ValidationError("\n".join(errors))
    return seen_codes


def check_stability(new_codes, reserved):
    """Published codes must never disappear: compare against the committed dist file."""
    previous = DIST / "taxonomy.json"
    if not previous.exists():
        return
    old = json.loads(previous.read_text())
    old_codes = {x["code"] for c in old["categories"] for x in c["codes"]}
    # A pre-1.0 migration may map the previous version's codes to new ones.
    for path in sorted((DATA / "migrations").glob("*.yml")):
        mig = yaml.safe_load(path.read_text())
        if mig.get("from") == old.get("version"):
            old_codes = {mig["codes"].get(c, c) for c in old_codes}
    retired = {r["code"] for r in reserved}
    removed = sorted(old_codes - set(new_codes) - retired)
    if removed:
        raise ValidationError(
            "These published codes were removed or renamed: " + ", ".join(removed)
            + "\nCodes are permanent. To retire one, add it to data/reserved.yml with a note."
        )


def render(version, reserved, categories):
    clean = [
        {
            "id": c["id"],
            "name": c["name"],
            "description": c["description"],
            "codes": [
                {"code": x["code"], "name": x["name"], "definition": x["definition"], "seeds": x["seeds"]}
                for x in c["codes"]
            ],
        }
        for c in categories
    ]
    out = {}
    out["taxonomy.json"] = json.dumps(
        {
            "name": "Human Taxonomy",
            "version": version,
            "license": "CC-BY-4.0",
            "homepage": "https://humanfield.ai",
            "reserved": reserved,
            "categories": clean,
        },
        indent=2,
        ensure_ascii=False,
    ) + "\n"
    out["categories.txt"] = "".join(f"{c['id']}\t{c['name']}\n" for c in clean)
    out["taxonomy.txt"] = "".join(
        f"{x['code']}\t{c['name']} > {x['name']}\n" for c in clean for x in c["codes"]
    )
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["code", "category_id", "category", "name", "definition", "seeds"])
    for c in clean:
        for x in c["codes"]:
            w.writerow([x["code"], c["id"], c["name"], x["name"], x["definition"], "|".join(x["seeds"])])
    out["codes.csv"] = buf.getvalue()
    return out


def main():
    check_only = "--check" in sys.argv
    version, reserved, categories = load()
    try:
        codes = validate(reserved, categories)
        check_stability(codes, reserved)
    except ValidationError as e:
        print("Validation failed:\n" + str(e))
        return 1
    files = render(version, reserved, categories)
    stale = [n for n, body in files.items() if not (DIST / n).exists() or (DIST / n).read_text() != body]
    if check_only:
        if stale:
            print("dist/ is out of date. Run: python scripts/build.py\nStale: " + ", ".join(stale))
            return 1
        print(f"OK: {len(categories)} categories, {len(codes)} codes, dist/ is up to date.")
        return 0
    DIST.mkdir(parents=True, exist_ok=True)
    for name, body in files.items():
        (DIST / name).write_text(body)
    print(f"Built v{version}: {len(categories)} categories, {len(codes)} codes -> dist/en/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
