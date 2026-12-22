"""Check that all eight influences are named in the skill, shown in the sampler
and used by a page about this project."""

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


def check_use(root):
    """Each README row must name an influence and link to a real section in docs/."""
    readme = (root / "README.md").read_text(encoding="utf-8")
    problems = []
    for name in NAMES:
        row = re.search(r"^\|.*\*\*" + re.escape(name) + r"\*\*.*$", readme, re.M)
        link = row and re.search(r"\]\((docs/[\w-]+\.md)(?:#([\w-]+))?\)", row[0])
        if not link or not (root / link[1]).exists():
            problems.append(f"{name}: no working page about this project")
        elif link[2]:
            page = (root / link[1]).read_text(encoding="utf-8")
            if link[2] not in map(anchor, re.findall(r"^#+ (.+)$", page, re.M)):
                problems.append(f"{name}: {link[1]} has no section #{link[2]}")
    return problems


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    found = check(root / "skills" / "human-first-technical-markdown") + check_use(root)
    print("\n".join(found) or "All eight influences are named, shown and used.")
    sys.exit(bool(found))
