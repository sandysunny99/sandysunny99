"""Check that README.md matches the data files and publishes nothing it shouldn't.

Run from the repo root: python scripts/verify-profile.py
Exits 1 and lists every problem found.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Private repositories: the public profile must never link to them.
PRIVATE_REPOS = {"sandysunny99/forgeguard-ai-dev", "sandysunny99/skillbridge-ats"}


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def main() -> int:
    problems: list[str] = []
    readme_raw = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = strip_comments(readme_raw)
    projects = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    certs = json.loads((ROOT / "data" / "certifications.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "data" / "profile.json").read_text(encoding="utf-8"))

    featured = [p for p in projects["projects"] if p.get("featured")]
    if len(featured) > 6:
        problems.append(f"{len(featured)} featured projects; GitHub pins hold 6")
    for p in featured:
        url = f"https://github.com/{p['repo']}"
        if url not in readme:
            problems.append(f"featured project {p['name']} has no link to {url}")
        if p["evidence_level"] not in projects["evidence_levels"]:
            problems.append(f"{p['name']}: unknown evidence level {p['evidence_level']}")
        for d in p["domains"]:
            if d not in projects["domains"]:
                problems.append(f"{p['name']}: unknown domain {d}")

    linked = set(re.findall(r"github\.com/(sandysunny99/[A-Za-z0-9_.-]+)", readme))
    for repo in sorted(linked & PRIVATE_REPOS):
        problems.append(f"README links to private repository {repo}")

    for c in certs["certifications"]:
        if c["status"] != "verified" and re.search(rf"\b{re.escape(c['code'])}\b", readme):
            problems.append(f"certification {c['code']} appears in README but is {c['status']}")
        if c["status"] == "verified" and not c.get("credential_url"):
            problems.append(f"certification {c['code']} is marked verified without a credential URL")

    for name in ("banner-dark.svg", "banner-light.svg"):
        if not (ROOT / "assets" / name).is_file():
            problems.append(f"missing assets/{name}")

    for line in readme.splitlines():
        for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", line):
            if not (ROOT / target).exists():
                problems.append(f"broken relative link: {target}")
    for target in re.findall(r'(?:src|srcset)="(?!https?://)([^"]+)"', readme):
        if not (ROOT / target).exists():
            problems.append(f"missing image: {target}")

    for p in problems:
        print(f"FAIL {p}")
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
