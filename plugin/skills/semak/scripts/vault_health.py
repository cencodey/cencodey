"""Read-only Obsidian vault health check: dead [[links]] and orphan notes. Writes nothing."""
import re, sys, collections
from pathlib import Path

SKIP = {".obsidian", ".trash", ".git"}
LINK = re.compile(r"!?\[\[([^\]|#^]*)[^\]]*\]\]")
FENCE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # links inside code are not links


def scan(root: Path):
    files = [p for p in root.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(root).parts)]
    notes = [p for p in files if p.suffix == ".md"]
    by_name = collections.defaultdict(list)  # Obsidian resolves by name, with or without .md
    for p in files:
        rel = p.relative_to(root).as_posix()
        for key in {p.name.lower(), p.stem.lower() if p.suffix == ".md" else None,
                    rel.lower(), rel[:-3].lower() if p.suffix == ".md" else None} - {None}:
            by_name[key].append(p)
    dead, incoming = [], collections.Counter()
    for n in notes:
        text = FENCE.sub("", n.read_text(errors="ignore"))
        for target in LINK.findall(text):
            t = target.strip().lower()
            if not t:  # [[#heading]] points inside the same note
                continue
            hits = by_name.get(t) or by_name.get(t.split("/")[-1])
            if hits:
                incoming.update(h for h in hits if h != n)
            else:
                dead.append((n.relative_to(root).as_posix(), target.strip()))
    orphans = [n.relative_to(root).as_posix() for n in notes if not incoming[n]]
    return notes, dead, orphans


if __name__ == "__main__":
    notes, dead, orphans = scan(Path(sys.argv[1]))
    print(f"notes={len(notes)} dead_links={len(dead)} orphans={len(orphans)}")
    print("\n## DEAD LINKS (note -> missing target)")
    for n, t in sorted(dead):
        print(f"{n} -> {t}")
    print("\n## ORPHANS (no other note links here)")
    print("\n".join(sorted(orphans)))
