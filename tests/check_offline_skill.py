"""Check the installed folder alone. Run with Python 3.9+ and no dependencies."""
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))")
DEFINITION = re.compile(r"^\s*\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", re.M)
SOURCES = Path("references/tutorials.md")


def anchors(markdown):
    # GitHub-style slugs for the ATX headings used by this skill.
    result = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, re.M):
        base = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        slug = base
        suffix = 0
        while slug in result:
            suffix += 1
            slug = f"{base}-{suffix}"
        result.add(slug)
    return result


def inspect(root):
    errors = []
    files = {p: p.read_text(encoding="utf-8") for p in root.rglob("*.md")}
    if root / "SKILL.md" not in files or root / SOURCES not in files:
        errors.append("Missing entry point or attribution index")
    local = 0
    for page, content in files.items():
        name = page.relative_to(root)
        if name != SOURCES and re.search(r"(?:https?://|www\.)", content, re.I):
            errors.append(f"{name}: external source in operating text")
        for pattern in (LINK, DEFINITION):
            for match in pattern.finditer(content):
                dest = urlsplit(next(g for g in match.groups() if g))
                if dest.scheme in ("https", "http"):
                    # Operating-text URLs have already been reported above.
                    if match.group().startswith("!"):
                        errors.append(f"{name}: remote image")
                    continue
                local += 1
                path = unquote(dest.path)
                target = (page.parent / path).resolve() if path else page
                if dest.scheme or dest.netloc or path.startswith("/") or root not in target.parents:
                    errors.append(f"{name}: target outside the package: {match.group()}")
                elif not target.is_file():
                    errors.append(f"{name}: missing {target.relative_to(root)}")
                elif dest.fragment and target in files and unquote(dest.fragment) not in anchors(files[target]):
                    errors.append(f"{name}: missing heading {dest.fragment} in {target.name}")
    return len(files), local, errors


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "surface-modeling"
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp).resolve() / "surface-modeling"
        shutil.copytree(source, root, symlinks=True)
        if any(p.is_symlink() for p in root.rglob("*")):
            raise SystemExit("The isolated package contains a symlink; bundle the referenced content.")
        pages, links, errors = inspect(root)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Offline package OK: {pages} Markdown files, {links} local references checked.")


if __name__ == "__main__":
    main()
