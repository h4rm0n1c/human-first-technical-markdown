"""Check that all eight influences are named in SKILL.md and shown in influences.md."""

import pathlib
import re
import sys

NAMES = (
    "Sams Teach Yourself", "For Dummies", "The Complete Idiot's Guide",
    "Oxford Very Short Introductions", "DK Big Ideas Simply Explained",
    "O'Reilly", "The Missing Manual", "Feynman technique",
)


def anchor(heading):
    return re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-")


def check(skill_dir):
    skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    page = skill_dir / "references" / "influences.md"
    text = page.read_text(encoding="utf-8") if page.exists() else ""
    sections = {}
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        heading, _, body = part.partition("\n")
        sections[anchor(heading)] = body

    problems = []
    for name in NAMES:
        link = re.search(
            r"\[" + re.escape(name) + r"\]\(references/influences\.md#([\w-]+)\)", skill)
        if not link:
            problems.append(f"{name}: SKILL.md does not link to a passage")
            continue
        body = sections.get(link[1], "")
        if name.lower() not in body.lower():
            problems.append(f"{name}: no passage at #{link[1]}")
        elif "**The move.**" not in body:
            problems.append(f"{name}: the passage never names its move")
    return problems


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    found = check(root / "skills" / "human-first-technical-markdown")
    print("\n".join(found) or "All eight influences are named and shown.")
    sys.exit(bool(found))
