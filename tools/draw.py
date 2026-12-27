"""Draw the GitHub profile illustrations. Run with Python 3.10+; no dependencies."""

import itertools
import re
from math import sin, sqrt
from pathlib import Path
from random import Random

OUT = Path(__file__).resolve().parents[1] / "art"
OUT.mkdir(exist_ok=True)
rng = Random(9)
pick, roll = rng.choice, rng.randint
buf = []
emit = buf.append

CSS = """
@keyframes fade{0%,100%{opacity:.2}50%{opacity:1}}
@keyframes glint{0%,80%,100%{opacity:0}90%{opacity:1}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(1.3px)}}
@keyframes float{0%,100%{transform:translate(0)}50%{transform:translate(4px,-3px)}}
@keyframes wave{0%,100%{transform:translateX(-2px);opacity:.2}50%{transform:translateX(3px);opacity:1}}
@keyframes rail{from{transform:translateX(-326px)}to{transform:translateX(308px)}}
@keyframes comet{0%{transform:translate(0);opacity:0}2%{opacity:1}9%,100%{transform:translate(-85px,34px);opacity:0}}
@keyframes drift{from{transform:translateX(-12px)}to{transform:translateX(12px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes meter{0%,100%{transform:scaleY(.2)}50%{transform:scaleY(1)}}
@keyframes sweep{0%,70%{transform:translateX(-345px)}100%{transform:translateX(348px)}}
@keyframes flick{0%,75%,100%{transform:rotate(0)}87%{transform:rotate(18deg)}}
@keyframes paddle{0%,100%{transform:rotate(-16deg)}48%{transform:rotate(20deg)}}
@keyframes page{0%,50%,96%,100%{opacity:0;transform:scaleX(1)}55%{opacity:1;transform:scaleX(1)}90%{opacity:1;transform:scaleX(-1)}95%{opacity:0;transform:scaleX(-1)}}
@keyframes bubble{0%{transform:translateY(3px);opacity:0}25%,60%{opacity:1}100%{transform:translate(2px,-9px);opacity:0}}
@keyframes turn{0%{opacity:1}6.25%,100%{opacity:0}}
@keyframes launch{0%,100%{transform:translateY(1px)}50%{transform:translateY(-5px)}}
@keyframes thrust{0%,100%{transform:scaleY(.6)}50%{transform:scaleY(1.12)}}
@keyframes ember{0%{transform:translateY(0);opacity:0}25%,60%{opacity:1}100%{transform:translate(6px,-23px);opacity:0}}
@keyframes pulse{0%,20%{transform:translateX(-6px)}90%,100%{transform:translateX(120px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.meteor,.shine,.leaf,.frame{opacity:0}}
"""


def save(name, w, h, title, desc):
    css = "".join(
        line
        for line in CSS.splitlines()
        if not line.startswith("@keyframes")
        or line.split("{")[0].split()[1] + " " in "".join(buf)
    )
    data = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w * 3}" height="{h * 3}" role="img">
<title>{title}</title><desc>{desc}</desc>
<style>{css}</style>
<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="6"/></clipPath></defs>
<g clip-path="url(#frame)" shape-rendering="crispEdges">
{"".join(buf)}</g></svg>
"""
    target = OUT / (name + ".svg")
    target.write_text(data, encoding="utf8", newline="\n")
    save_still(target)
    buf.clear()


def save_still(target):
    """Embedded SVGs may not inherit their host's media preferences."""
    scene = target.read_text(encoding="utf8")
    scene = re.sub(
        r"<style>.*?</style>",
        "<style>.meteor,.shine,.leaf,.frame{opacity:0}</style>",
        scene,
    )
    scene = re.sub(r' style="[^"]*animation:[^"]*"', "", scene)
    target.with_name(target.stem + "-still.svg").write_text(
        scene, encoding="utf8", newline="\n"
    )


def group(attrs=""):
    emit("<g " + attrs + ">")


def end():
    emit("</g>\n")


def anim(name, duration, delay=0, easing="ease-in-out", origin="", cls=""):
    pivot = f"transform-origin:{origin};" if origin else ""
    group(
        f'class="{cls}" style="{pivot}animation:{name} {duration}s {easing} {delay}s infinite"'
    )


def paint(c):
    return "url(#" + c[1:] + ")" if c.startswith("@") else "#" + c


def gradient(name, colors, radial=False, horizontal=False):
    kind = "radialGradient" if radial else "linearGradient"
    direction = "" if radial else ('x2="1" y2="0"' if horizontal else 'x2="0" y2="1"')
    emit(f'<{kind} id="{name}" {direction}>')
    for i, c in enumerate(colors):
        color, _, opacity = c.partition("/")
        emit(
            f'<stop offset="{i / (len(colors) - 1):.3f}" stop-color="#{color}" stop-opacity="{opacity or 1}"/>'
        )
    emit(f"</{kind}>\n")


def path(d, c, attrs=""):
    if d:
        emit(f'<path fill="{paint(c)}" d="{d}" {attrs}/>')


def box(x, y, w, h=1):
    return f"M{x} {y}h{w}v{h}h{-w}z"


def rect(x, y, w, h, c, attrs=""):
    path(box(x, y, w, h), c, attrs)


def oval(x, y, rx, ry, c):
    emit(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{paint(c)}" shape-rendering="geometricPrecision"/>'
    )


def disc(x, y, r, c):
    d = ""
    for j in range(-r, r + 1):
        dx = round(sqrt((r + 0.25) ** 2 - j * j))
        d += box(x - dx, y + j, 2 * dx + 1)
    path(d, c)


def sprite(x, y, rows, palette, scale=1):
    for color, fill in palette.items():
        d = ""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == color:
                    d += box(x + i * scale, y + j * scale, scale, scale)
        path(d, fill)


def star(x, y, c="fff8ce", r=2):
    path(box(x - r, y, r * 2 + 1) + box(x, y - r, 1, 2 * r + 1), c)


def stars(w, h, n, colors):
    for k in range(5):
        anim("fade", 2 + k, -k * 0.7)
        path(
            "".join(box(roll(2, w - 2), roll(1, h), 1) for _ in range(n // 5)),
            pick(colors),
        )
        end()
    for i in range(n // 10):
        anim("glint", roll(3, 7), -i * 0.73)
        star(roll(3, w - 4), roll(3, h), r=pick([1, 1, 2]))
        end()


def lights():
    gradient("glow", ["fff2a8", "ff9644/.55", "ff512b/0"], True)
    gradient("halo", ["ffdb83/.9", "ff7375/.5", "ef4290/0"], True)


def sky():
    gradient(
        "sky", ["111343", "302971", "6742a0", "bb579e", "ff7d79", "ffc475", "ffe69c"]
    )
    rect(0, 0, 480, 143, "@sky")
    lights()
    oval(243, 112, 165, 78, "@halo")
    stars(480, 78, 180, ["e2bdff", "fff6dd", "aba8ff", "fff"])
    for x, y, s, delay in [(125, 6, 9, -0.1), (407, 11, 13, -6), (301, 0, 15, -10)]:
        anim("comet", s, delay, "linear", cls="meteor")
        path(f"M{x} {y}l38 -14 -36 16z", "ffdbed")
        star(x, y + 1, r=1)
        end()
    # Bands of illuminated cloud, with a different drift rate per layer.
    for layer, cols in enumerate(
        [("7442a0", "bd66c0"), ("c75a99", "ff9290"), ("f77980", "ffc48a")]
    ):
        anim("drift", 25 - layer * 3, -layer * 6, "ease-in-out alternate")
        for i in range(11):
            x = roll(-45, 455)
            y = roll(43, 67) + layer * 17
            if 70 < x < 330 and y < 74:
                continue
            width = roll(14, 78)
            d = box(x, y, width)
            for _ in range(6):
                u = roll(0, width - 4)
                h = roll(1, 5)
                d += box(x + u, y - h, roll(3, width - u), h)
            path(d, cols[0], 'opacity=".65"')
            path(
                box(x + 3, y + 1, width - 5) + box(x - 10, y + 3, roll(4, 20)), cols[1]
            )
        end()
    oval(243, 113, 60, 60, "@glow")
    disc(243, 113, 23, "fff8b5")
    path(
        box(211, 107, 30) + box(254, 99, 32) + box(252, 113, 22, 2) + box(217, 117, 35),
        "ffd18a",
    )


def ridge(points, base, shade, snow=None):
    """Step the mountain contours and paint broken snowfields on the sunny side."""
    ys = []
    for (x, a), (x2, b) in itertools.pairwise(points):
        noise = 0
        for i in range(x, x2):
            noise = noise * 0.78 + rng.uniform(-1.3, 1.3)
            ys.append(round(a + (b - a) * (i - x) / (x2 - x) + noise))
    ys.append(points[-1][1])

    def area(start, stop, color, shift=0):
        if start >= stop:
            return
        d = f"M{start} {base}V{ys[start] + shift}"
        last = ys[start]
        for x in range(start + 1, stop + 1):
            if ys[x] != last:
                d += f"H{x}v{ys[x] - last}"
                last = ys[x]
        path(d + f"H{stop}V{base}Z", color)

    area(0, 480, shade)
    for i in range(1, len(points) - 1):
        a, b = points[i]
        if b >= points[i - 1][1] or b >= points[i + 1][1]:
            continue
        direction = 1 if a < 240 else -1
        edge = points[i + direction][0]

        d, cap = "", ""
        width = abs(edge - a)
        for j in range(width):
            x = a + j * direction
            thick = max(1, round((width - j) * 0.55 + 3 * sin(j * 0.6) + roll(-2, 2)))
            d += box(x, ys[x], 1, min(base - ys[x], thick))
            if snow and j < width * 0.65:
                cap += box(
                    x, ys[x], 1, max(1, round((width * 0.65 - j) * 0.29) + roll(-2, 2))
                )
        path(d, base_shade[shade])
        if snow:
            path(cap, snow)
            for j in range(1, min(12, width)):
                x = a - j * direction
                if j < 6 or roll(0, 1):
                    rect(x, ys[x], 1, max(1, 7 - j + roll(-2, 1)), base_shade[shade])


base_shade = {"ad548b": "fb9079", "654180": "b86796", "343065": "80519a"}


def landscape():
    ridge(
        [
            (0, 79),
            (110, 80),
            (170, 112),
            (190, 101),
            (210, 117),
            (222, 111),
            (242, 124),
            (278, 106),
            (294, 113),
            (330, 87),
            (410, 84),
            (480, 80),
        ],
        144,
        "ad548b",
        "ffe5b6",
    )
    ridge(
        [
            (0, 77),
            (50, 97),
            (88, 69),
            (119, 94),
            (133, 87),
            (170, 107),
            (187, 121),
            (205, 115),
            (226, 132),
            (255, 136),
            (274, 122),
            (286, 125),
            (327, 91),
            (347, 100),
            (385, 67),
            (397, 80),
            (411, 73),
            (480, 106),
        ],
        144,
        "654180",
        "ffb69e",
    )
    ridge(
        [
            (0, 73),
            (22, 87),
            (49, 63),
            (94, 107),
            (112, 100),
            (141, 120),
            (171, 127),
            (196, 139),
            (271, 143),
            (308, 129),
            (341, 108),
            (358, 117),
            (394, 94),
            (410, 97),
            (451, 55),
            (480, 76),
        ],
        145,
        "343065",
        "dd92b5",
    )


def bridge():
    # Stone viaduct and the evening express.
    ink = "261f4c"
    for x in range(0, 480, 32):
        path(f"M{x} 131h32v17h-4v-5q-12 -20 -24 0v5h-4z", ink)
        path(box(x, 136, 4) + box(x + 28, 136, 4), "50336a")
    rect(0, 130, 480, 3, ink)
    rect(0, 130, 480, 1, "995183")
    group('transform="translate(172 0)"')
    anim("rail", 22, -11, "linear")

    for x in range(0, 140, 28):
        rect(x, 122, 27, 7, "382144")
        rect(x + 2, 121, 23, 1, "76405e")
        rect(x, 127, 27, 1, "e7584b")
        rect(x, 129, 28, 1, ink)
        for i in range(6):
            rect(x + 2 + i * 4, 124, 3, 2, pick(["ffbc55", "fff29b", "ff8b52"]))
    path("M139 122h2l6 5v2h-8z", "392446")
    rect(141, 125, 3, 1, "ffcd84")
    oval(147, 127, 9, 6, "@glow")
    rect(146, 127, 2, 1, "fffbbb")
    end()
    end()


def pine(x, y, h, ink, highlight=None):
    d = box(x, y - h, 1, h)
    rim = ""
    for i in range(2, h - h // 9):
        length = round(i * (0.14 + 0.09 * (i % max(3, h // 7)) / (h // 7 or 1)))
        left = round(length * rng.uniform(0.6, 1.3))
        right = round(length * rng.uniform(0.55, 1.25))
        d += box(x - left, y - h + i, 1 + left + right)
        if highlight and roll(0, 3) == 0:
            rim += box(x + (right if x < 240 else -left), y - h + i, 1)
    path(d, ink)
    if highlight:
        path(rim, highlight)


def shore():
    for side in range(2):
        group('transform="translate(480 0) scale(-1 1)"' if side else "")
        path("M0 104L108 126L186 142H0Z", "252456")
        for x in range(5, 187, 4):
            pine(x, 112 + x // 6, roll(4, 13), "252456")
        for i in range(15):
            x = roll(71, 174)
            y = roll(130, 140) + max(-10, (x - 148) // 4)
            w = roll(5, 11)
            rect(x, y, w, 7, "4c325c")
            path(f"M{x - 1} {y}l4 -4h{w - 5}l3 4z", "19183b")
            for u in range(x + 1, x + w - 1, 3):
                rect(u, y + 2, 1, 2, pick(["ffdc80", "ff885b", "9a526a"]))
        path("M0 117L120 140L197 142V148H0Z", "161940")
        for x in range(8, 125, 6):
            pine(x, 125 + x // 6, roll(8, 24), "161940")
        end()


def lake():
    gradient("lake", ["ff9c76", "c56395", "704893", "393276", "191946", "111335"])
    rect(0, 144, 480, 76, "@lake")
    gradient(
        "edge",
        ["171e50", "252667/.6", "523584/.12", "252667/.6", "171e50"],
        horizontal=True,
    )
    rect(0, 144, 480, 76, "@edge")
    for x in range(0, 480, 32):
        path(
            "".join(
                box(x + roll(-5, 3), 144 + y, roll(3, 10)) for y in range(0, 11, 2)
            ),
            "362454",
            'opacity=".55"',
        )
    for i in range(6):
        anim("wave", 2 + i * 0.51, -i * 0.79)
        for color in ["ff8e93", "ffb28c", "9f69d6", "272465"]:
            d = ""
            for j in range(14):
                x, y = roll(0, 479), roll(144, 212)
                d += box(x, y, roll(2, 17))
            path(d, color, 'opacity=".41"')
        for col in ["ff9863", "ffd071", "fff7b1"]:
            d = ""
            for j in range(12):
                y = roll(144, 200 if col != "fff7b1" else 178)
                radius = (y - 144) // 2 + 6
                d += box(243 + roll(-radius, radius) - 4, y, roll(1, 13))
            path(d, col)
        end()
    for x in [100, 139, 164, 326, 347, 378]:
        anim("wave", roll(2, 5), -x % 4)
        path(
            "".join(
                box(x + roll(-3, 3), y, roll(1, 5))
                for y in range(144, roll(151, 167), 2)
            ),
            "ffb969",
        )
        end()


def canoe():
    group('transform="translate(174 175)"')
    anim("drift", 17, -8, "ease-in-out alternate")
    anim("wave", 3, -1)
    path(box(-21, 3, 43) + box(-16, 5, 34) + box(-10, 7, 17), "211642")
    path(box(16, 3, 6) + box(14, 6, 7) + box(19, 8, 3) + box(15, 11, 6), "ffbc69")
    end()
    anim("bob", 3, -1)
    path("M-27 -6l12 3h31l12 -4 -5 6 -7 3h-34l-5 -3z", "120f2f")
    path("M-25 -6l9 2h32l10 -3 -3 2 -7 2h-33z", "ff9264")
    sprite(
        -8,
        -20,
        [
            "....rrr....",
            "...rrrro...",
            "..rrrrrro..",
            "..dddddso..",
            "..dddssoo..",
            "...dddss...",
            "..rroooo...",
            "..bdddbb...",
            ".bdddddbo..",
            ".bdddddbbo.",
            "bdddddbbboo",
            "bdddddbdd..",
            "bdddddbdd..",
            "dddddddddb.",
            "dddddddddd.",
            "ddddddddddd",
            "ddddddddddd",
        ],
        {"r": "ef4240", "d": "191434", "b": "3c2851", "o": "ffa765", "s": "ce7057"},
    )
    anim("bob", 1.6)
    path("M-5 -14h-5l-4 -2h-5l-4 2h5l5 2h8z", "ff5145")
    end()
    anim("paddle", 3, origin="0px -10px")
    path("M4 -15l-14 18 -2 -1 15 -18z", "251531")
    path("M-7 -3l2 2 -5 6h-4z", "180e2a")
    end()
    rect(18, -11, 1, 8, "42253e")
    oval(19, -9, 12, 12, "@glow")
    rect(17, -11, 4, 5, "ff9548")
    rect(18, -10, 2, 3, "fffbb0")
    rect(17, -12, 4, 1, "4e2838")
    end()
    end()
    end()


def foreground():
    for side in range(2):
        group('transform="translate(480 0) scale(-1 1)"' if side else "")
        path("M0 134L68 152L112 161L95 163H0Z", "101638")
        for x in range(0, 97, 8):
            pine(x, 143 + x // 5, roll(12, 34) + max(0, 50 - x), "101638", "594385")
        end()
    # Jetty with a little passenger waiting for the boat.
    ink = "0b0b25"
    path("M352 182H480V212H444L427 199H361Z", ink)
    for y in range(182, 199, 3):
        x = 352 + (y - 182) // 2
        rect(x, y, 128, 2, "34204e")
        rect(x, y, roll(20, 78), 1, "935171")
        rect(x + roll(4, 12), y + 1, roll(12, 38), 1, "643c67")
    for x in [361, 420]:
        rect(x, 177, 5, 32, ink)
        rect(x, 177, 5, 1, "f39376")
        rect(x, 178, 1, 20, "62355c")
    sprite(
        373,
        164,
        [
            "x......x...",
            "xx....xx...",
            "xxxxxxxx...",
            "xxxxxxxx...",
            "xxxxxxxx...",
            "xxxxxxx....",
            ".xxxxxx....",
            "..xxxxx....",
            "..xxxxxx...",
            "..xxxxxxx..",
            ".xxxxxxxx..",
            ".xxxxxxxxx.",
            "xxxxxxxxxx.",
            "xxxxxxxxxx.",
            "xxxxxxxxxx.",
            "xxxxxxxxxx.",
            "xxxxxxxxxx.",
            "xxxxxxxxxx.",
            ".xxxxxxxxxx",
            "..xxxxxxxxx",
        ],
        {"x": ink},
    )
    anim("flick", 4, origin="382px 182px")
    path("M380 181h9v2h3v5h-2v3h-3v-2h2v-5h-9z", ink)
    end()
    for x, h in [(5, 155), (32, 97), (62, 56), (435, 59), (457, 101), (479, 139)]:
        pine(x, 190, h, ink, "493366")
    for side in range(2):
        group('transform="translate(480 0) scale(-1 1)"' if side else "")
        path("M0 161L41 177L77 187L90 199L146 212H0Z", ink)
        for x in range(0, 137, 3):
            y = 167 + round(4 * sqrt(x))
            h = roll(2, 12)
            path(f"M{x} {y + 5}l{roll(-5, 5)} -{h} 3 {h}z", ink)
        end()
    for i in range(21):
        anim("float", roll(3, 7), -i * 0.9)
        anim("fade", roll(2, 5), -i * 0.65)
        x = pick([roll(9, 120), roll(374, 470)])
        y = roll(143, 208)
        oval(x, y, 4, 4, "@glow")
        rect(x, y, 1, 1, "ffed8c")
        end()
        end()


# Each hexadecimal digit column is a row of the original bitmap lettering.
FONT = {
    "Y": (8, "c3 c3 66 3c 18 18 18 18 18"),
    "a": (6, "00 00 1e 03 1f 33 33 33 1f"),
    "s": (6, "00 00 1f 30 30 1e 03 03 3e"),
    "h": (6, "30 30 3e 33 33 33 33 33 33"),
    "M": (9, "183 1c7 1ef 1bb 193 183 183 183 183"),
    "i": (2, "3 0 3 3 3 3 3 3 3"),
    "r": (5, "00 00 1b 1c 18 18 18 18 18"),
    " ": (3, "0"),
}


def lettering(text, x, y, scale):
    width = (sum(FONT[c][0] + 1 for c in text) - 1) * scale
    cursor = x - width // 2
    d = ""
    for ch in text:
        w, rows = FONT[ch]
        for j, code in enumerate(rows.split()):
            bits = f"{int(code, 16):0{w}b}"
            for i, b in enumerate(bits):
                if b == "1":
                    d += box(cursor + i * scale, y + j * scale, scale, scale)
        cursor += (w + 1) * scale
    return d


def nameplate():
    text = lettering("Yash Mishra", 240, 30, 4)
    gradient("cream", ["fffff3", "fff4ca", "ffd0a2"])
    emit(
        f'<defs><path id="name" d="{text}"/><clipPath id="mask"><use xlink:href="#name"/></clipPath></defs>'
    )
    for dy, fill, stroke, weight in [
        (5, "301444", "301444", 4),
        (0, "bd4374", "39174c", 4),
        (3, "d65168", "d65168", 0),
        (0, "@cream", "fff4da", 0),
    ]:
        emit(
            f'<use xlink:href="#name" y="{dy}" fill="{paint(fill)}" stroke="{paint(stroke)}" stroke-width="{weight}"/>'
        )
    group('clip-path="url(#mask)"')
    anim("sweep", 10, -1, "linear", cls="shine")
    path("M215 68l19 -40h22l-19 40zM243 68l19 -40h5l-19 40z", "fff", 'opacity=".65"')
    end()
    end()
    for x, y in [(75, 36), (407, 47), (84, 56), (394, 30)]:
        anim("fade", 3, -x / 100)
        star(x, y, r=3)
        end()


def hero():
    sky()
    landscape()
    bridge()
    shore()
    lake()
    canoe()
    foreground()
    nameplate()
    save(
        "dusk",
        480,
        212,
        "Yash Mishra",
        "An evening train crosses a mountain lake as a red-scarfed traveler paddles toward a cat on the pier.",
    )


if __name__ == "__main__":
    hero()
