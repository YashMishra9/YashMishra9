"""Paint the existing Platane/snk board in the same twilight palette as the profile."""

import xml.etree.ElementTree as ET
from pathlib import Path

DIST = Path(__file__).resolve().parents[1] / "dist"
THEME = """
:root{--cb:#120c30;--cs:#fff49a;--ce:#2b2351;--c0:#2b2351;--c1:#7960bd;--c2:#d668a0;--c3:#fb8768;--c4:#ffce77}
.s{fill:#fff39e;stroke:#ffbf68;stroke-width:1px}
.s0{fill:#fffde1;filter:drop-shadow(0 0 5px #ffac49)}
.c{rx:1px;ry:1px}
"""
BACKDROP = """<defs><linearGradient id="twilight" x2="0" y2="1">
<stop stop-color="#100e2b"/><stop offset="1" stop-color="#23183e"/>
</linearGradient></defs>
<rect x="-16" y="-32" width="880" height="192" rx="11" fill="url(#twilight)"/>"""


def draw():
    raw = (DIST / "github-snake-dark.svg").read_text(encoding="utf8")
    if "--cs:" not in raw or 'viewBox="-16 -32 880 192"' not in raw:
        raise ValueError("Check the snake generator's canvas and palette")
    for suffix, media in [
        ("", "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"),
        ("-still", "*{animation:none!important}"),
    ]:
        scene = raw.replace("</style>", THEME + media + "</style>" + BACKDROP, 1)
        ET.fromstring(scene)
        (DIST / f"trail{suffix}.svg").write_text(scene, encoding="utf8", newline="\n")


if __name__ == "__main__":
    draw()
