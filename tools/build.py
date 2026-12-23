import json
import re
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
VERSIONS = ("bright", "evening")
MODS = ("usage", "context", "limits")


def minify(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(";}", "}").strip()


def folder_name(mods):
    if not mods:
        return "none"
    return "all" if mods == MODS else "-".join(mods)


def build(version, mods):
    theme = json.loads((SRC / "theme.json").read_text(encoding="utf-8"))
    variant = json.loads((SRC / f"{version}.json").read_text(encoding="utf-8"))
    theme["colors"].update(variant["colors"])
    sources = [SRC / "base.css", SRC / f"{version}.css", *(SRC / "mods" / f"{mod}.css" for mod in mods)]
    theme["css"] = "\n".join(minify(path.read_text(encoding="utf-8")) for path in sources)
    target = ROOT / "themes" / folder_name(mods) / f"cloudbreaker-{version}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps({"name": variant["name"], **theme}, indent=2) + "\n", encoding="utf-8")
    print(target.relative_to(ROOT))


for count in range(len(MODS) + 1):
    for mods in combinations(MODS, count):
        for version in VERSIONS:
            build(version, mods)
