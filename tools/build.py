import json
import re
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
MODS = ("usage", "context", "limits")
THEME_SELECTOR = "html[data-theme-id]"


def minify(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(";}", "}").strip()


def scope(css, condition):
    rules = []
    for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
        scoped = []
        for selector in selectors.split(","):
            selector = " ".join(selector.split())
            if selector.startswith(THEME_SELECTOR):
                scoped.append(THEME_SELECTOR + condition + selector[len(THEME_SELECTOR) :])
            else:
                scoped.append(f"{THEME_SELECTOR}{condition} {selector}")
        rules.append(f"{','.join(scoped)}{{{body.strip()}}}")
    return "\n".join(rules)


def read_json(name):
    return json.loads((SRC / name).read_text(encoding="utf-8"))


def read_css(path):
    return path.read_text(encoding="utf-8")


def folder_name(mods):
    if not mods:
        return "none"
    return "all" if mods == MODS else "-".join(mods)


def build(mods):
    theme = read_json("theme.json")
    bright = read_json("bright.json")
    evening = read_json("evening.json")
    # Bright is the light-mode version and Evening the dark-mode one, like Ocean's light base and dark variant.
    bundle = {
        "version": theme["version"],
        "name": theme["name"],
        "appearance": "light",
        "canvas": theme["canvas"],
        "accent": theme["accent"],
        "colors": {**theme["colors"], **bright["colors"]},
        "variants": {"dark": {**theme["colors"], **evening["colors"]}},
        "css": "\n".join(
            [
                minify(read_css(SRC / "base.css")),
                minify(scope(read_css(SRC / "bright.css"), ":not(.dark)")),
                minify(scope(read_css(SRC / "evening.css"), ".dark")),
                *(minify(read_css(SRC / "mods" / f"{mod}.css")) for mod in mods),
            ]
        ),
    }
    target = ROOT / "themes" / folder_name(mods) / "cloudbreaker.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")
    print(target.relative_to(ROOT))


for count in range(len(MODS) + 1):
    for mods in combinations(MODS, count):
        build(mods)
