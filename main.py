"""Sorts files into folders by extension."""
from pathlib import Path

def organize(folder):
    moved = []
    for f in sorted(Path(folder).iterdir()):
        if f.is_file():
            target = f.parent / (f.suffix[1:].lower() or "other") / f.name
            if target.exists():
                continue
            target.parent.mkdir(exist_ok=True)
            f.rename(target)
            moved.append(f"{f.name} -> {target.parent.name}/")
    return moved


if __name__ == "__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        for n in ["photo.jpg", "notes.txt", "report.pdf", "todo.txt"]:
            (Path(d) / n).touch()
        print("\n".join(organize(d)))
