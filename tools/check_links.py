"""Checks every relative link and anchor in the repository's Markdown files (and llms.txt).

Usage: python tools/check_links.py      exit code 1 if anything is broken

Anchors follow GitHub's rules: heading text, lower case, punctuation removed (except - and _),
spaces replaced by '-', duplicates numbered -1, -2, ...
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMG = re.compile(r"<img [^>]*src=\"([^\"]+)\"")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*```")


def strip_code(text: str) -> list[str]:
    lines, inside = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            inside = not inside
            lines.append("")
            continue
        lines.append("" if inside else re.sub(r"`[^`]*`", "", line))
    return lines


def slug(heading: str) -> str:
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # ссылки в заголовке -> текст
    heading = heading.replace("`", "").replace("*", "")
    heading = re.sub(r"[^\w\- ]", "", heading.lower())
    return heading.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found, counts = set(), {}
    inside = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            inside = not inside
            continue
        m = None if inside else HEADING.match(line)
        if not m:
            continue
        base = slug(m.group(2))
        n = counts.get(base, 0)
        counts[base] = n + 1
        found.add(base if n == 0 else f"{base}-{n}")
    return found


def main() -> int:
    files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts] + [ROOT / "llms.txt"]
    cache, errors, checked = {}, [], 0
    for path in files:
        for number, line in enumerate(strip_code(path.read_text(encoding="utf-8")), 1):
            for target in LINK.findall(line) + IMG.findall(line):
                if re.match(r"^(https?:|mailto:)", target):
                    continue
                checked += 1
                file_part, _, anchor = target.partition("#")
                dest = (path.parent / unquote(file_part)).resolve() if file_part else path
                where = f"{path.relative_to(ROOT)}:{number}"
                if not dest.exists():
                    errors.append(f"{where}: missing file {target}")
                    continue
                if anchor:
                    if dest.suffix != ".md":
                        errors.append(f"{where}: anchor on non-Markdown file {target}")
                        continue
                    if dest not in cache:
                        cache[dest] = anchors(dest)
                    if unquote(anchor).lower() not in cache[dest]:
                        errors.append(f"{where}: missing anchor {target}")
    for e in errors:
        print(e)
    print(f"{checked} relative links checked in {len(files)} files, {len(errors)} broken")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
