"""Run with: pytest"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402


def test_source_data_is_valid():
    _, reserved, categories = build.load()
    build.validate(reserved, categories)


def test_dist_is_up_to_date():
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout


def test_every_code_has_ten_lowercase_seeds():
    data = json.loads((ROOT / "dist" / "en" / "taxonomy.json").read_text())
    for cat in data["categories"]:
        for code in cat["codes"]:
            assert len(code["seeds"]) == 10, code["code"]
            assert all(s == s.lower() for s in code["seeds"]), code["code"]


def test_codes_match_their_category():
    data = json.loads((ROOT / "dist" / "en" / "taxonomy.json").read_text())
    for cat in data["categories"]:
        for code in cat["codes"]:
            assert code["code"].startswith(str(cat["id"])), code["code"]


def test_removing_a_published_code_needs_a_reserved_entry():
    import pytest
    with pytest.raises(build.ValidationError):
        build.check_stability({"1A": "x"}, [])
