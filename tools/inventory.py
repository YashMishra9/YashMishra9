"""Pixel inventory for the profile. Render wide and stacked layouts from one list."""

from math import cos, pi, sin

from covers import LETTERS
from draw import (
    anim,
    box,
    disc,
    emit,
    end,
    gradient,
    group,
    oval,
    path,
    rect,
    rng,
    roll,
    save,
    star,
)

CREAM = "fff2d6"


def pixel(text, x, y, c, scale=1):
    group(f'transform="translate({x} {y}) scale({scale})"')
    d = ""
    for n, ch in enumerate(text):
        for j, row in enumerate(bytes.fromhex(LETTERS[ch])):
            for i in range(5):
                if row & (16 >> i):
                    d += box(n * 6 + i, j, 1)
    path(d, c)
    end()


def textline(text, x, y, size=10, c=CREAM, anchor="start"):
    emit(
        f'<text x="{x}" y="{y}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="600" text-anchor="{anchor}" fill="#{c}" shape-rendering="geometricPrecision">{text}</text>'
    )


def spellbook():
    anim("bob", 2.8)
    path("M-22 -9h44v24h-17v2h-10v-2h-17z", "76264d")
    path("M-23 -8h46v21h-19v2h-8v-2h-19z", "dc5150")
    path("M-20 -11h40v22h-14v2h-12v-2h-14z", "e39157")
    path("M-19 -13h13v1h4v2h4v-2h4v-1h13v22h-13v1h-4v2h-4v-2h-4v-1h-13z", "ffda8a")
    for flip in (-1, 1):
        group(f'transform="scale({flip} 1)"')
        path("M1 -10h3v-2h4v-2h10v21h-11v1h-4v1h-2z", "fff7ca")
        path(
            box(4, -8, 10)
            + box(4, -5, 7)
            + box(4, -2, 11)
            + box(4, 1, 9)
            + box(4, 4, 6),
            "d68e64",
        )
        end()
    path("M-9 5h4v13l-2 -2 -2 2z", "ff434a")
    rect(-1, -10, 2, 21, "e6ac71")
    anim("page", 4.2, origin="0px 0px", cls="leaf")
    path("M0 -10l13 -9v20l-13 9z", "fffdec")
    end()
    end()
    anim("fade", 2)
    star(0, -19, "fff5ad", 4)
    end()


def flask():
    anim("bob", 2.1)
    path("M-7 -19h14v4h-2v7l10 13v9h-3v3h-24v-3h-3v-9l10 -13v-7h-2z", "bcffff")
    path("M-3 -15h6v8l10 13v7h-3v2h-20v-2h-3v-7l10 -13z", "3c5781")
    path("M-8 0h16l5 7v6h-3v2h-20v-2h-3v-6z", "1d99a5")
    path("M-8 0h16l4 7v3h-2v2h-20v-2h-2v-3z", "21ddb6")
    rect(-8, 0, 16, 2, "b4ffcb")
    path(box(-10, 4, 2, 6) + box(-8, 10, 3, 2) + box(-5, -18, 6), "f4fff8")
    for x, y, r in [(-5, 6, 1), (3, 9, 2), (7, 4, 1)]:
        anim("fade", 2, -x / 2)
        disc(x, y, r, "e5ffa9")
        end()
    end()
    for i, x in enumerate([0, -6, 4]):
        anim("bubble", 3, -i, cls="bubble")
        disc(x, -21, 1 + i % 2, "6dffdf")
        end()


def monitor():
    path("M-8 12h16v5h5v3h-26v-3h5z", "8264be")
    rect(-6, 13, 7, 4, "dda8fa")
    rect(-21, -18, 42, 32, "594484")
    rect(-21, -18, 42, 29, "d0aaff")
    rect(-19, -16, 38, 26, "8c68dc")
    rect(-17, -15, 34, 23, "161544")
    path(box(-16, -14, 32) + box(-16, -14, 1, 20), "362575")
    rect(13, 11, 4, 1, "8fffe4")
    # One quarter-turn loops exactly because all twelve edges have the same style.
    for i in range(16):
        a = i * pi / 32
        pts = []
        for j in range(8):
            x, y, z = [6 if j & (1 << k) else -6 for k in range(3)]
            pts.append(
                (
                    round(x * cos(a) - z * sin(a)),
                    round(y * 0.84 + (x * sin(a) + z * cos(a)) * 0.48) - 3,
                )
            )
        lines = ""
        for j, (x, y) in enumerate(pts):
            for bit in [1, 2, 4]:
                if not j & bit:
                    u, v = pts[j | bit]
                    lines += f"M{x} {y}L{u} {v}"
        anim(
            "turn",
            1.6,
            round(i * 0.1 - 1.6, 2),
            "steps(1,end)",
            cls="base" if i == 0 else "frame",
        )
        emit(f'<path d="{lines}" stroke="#85f7ff" fill="none"/>')
        path("".join(box(x, y, 2, 2) for x, y in pts), "f9edff")
        end()


def rocket():
    anim("launch", 3)
    anim("thrust", 0.52, origin="0px 10px")
    path("M-5 10h10v6h-2v4h-2v4h-2v-4h-2v-4h-2z", "ff7f4c")
    path("M-3 10h6v5h-2v4h-2v-4h-2z", "ffed8a")
    end()
    path("M-6 -2l-8 9v7l9 -5h10l9 5v-7l-8 -9z", "f0566b")
    path("M-8 -8l8 -13 8 13v16h-16z", "fff0dc")
    path("M3 -12l5 5v15h-5z", "d597ae")
    path("M-7 -9l7 -13 7 13z", "ff5260")
    rect(-6, 8, 12, 3, "746695")
    disc(0, -2, 4, "6d487c")
    disc(0, -2, 3, "38badd")
    rect(-2, -4, 2, 2, "b2fff7")
    end()


ITEMS = [
    (
        "LANGUAGES",
        "ffcc78",
        spellbook,
        ["C++  ·  C  ·  Java  ·  Python", "JavaScript  ·  TypeScript  ·  SQL"],
    ),
    (
        "DATA AND ML",
        "69f6d2",
        flask,
        ["PyTorch  ·  pandas  ·  NumPy", "PostgreSQL  ·  MySQL"],
    ),
    (
        "WEB AND GRAPHICS",
        "dab1ff",
        monitor,
        ["Three.js  ·  GLSL  ·  Tailwind CSS", "Supabase  ·  Prisma"],
    ),
    (
        "TOOLS AND CLOUD",
        "ff9fae",
        rocket,
        [
            "Git  ·  GitHub  ·  VS Code",
            "IntelliJ IDEA  ·  Vercel  ·  Netlify  ·  Azure",
        ],
    ),
]


def inventory(mobile):
    rng.seed(300)
    w, h = (240, 304) if mobile else (480, 152)
    gradient("panel", ["211944", "151431", "231842"])
    rect(0, 0, w, h, "10102d")
    for i, (name, c, icon, lines) in enumerate(ITEMS):
        x, y = (0, 76 * i) if mobile else (240 * (i % 2), 76 * (i // 2))
        group(f'transform="translate({x} {y})"')
        rect(2, 2, 236, 72, "4d3869")
        rect(3, 3, 234, 70, "@panel")
        path(box(4, 4, 232) + box(5, 70, 230, 2), "322250")
        path(
            box(3, 3, 14) + box(3, 3, 1, 10) + box(223, 72, 14) + box(236, 63, 1, 10), c
        )
        rect(5, 5, 2, 2, c)
        rect(233, 69, 2, 2, c)
        gradient(f"light{i}", [c + "/.53", c + "/.2", c + "/0"], True)
        group('transform="translate(36 38)"')
        oval(0, 0, 34, 34, f"@light{i}")
        path(box(-22, 25, 44, 2) + box(-17, 27, 34, 2), "0d0b2b")
        path(box(-22, 24, 44) + box(-18, 26, 36), c, 'opacity=".55"')
        for j in range(6):
            anim("fade", roll(2, 5), -j * 0.77)
            star(roll(17, 25) * (-1) ** j, roll(-23, 19), c, roll(0, 1))
            end()
        icon()
        end()
        pixel(name, 70, 15, c, 1.28)
        textline(lines[0], 70, 42)
        textline(lines[1], 70, 58, 9.1 if i == 3 else 10)
        end()
    save(
        "inventory" + ("-mobile" if mobile else ""),
        w,
        h,
        "Tech stack",
        " | ".join(name + ": " + ", ".join(lines) for name, _, _, lines in ITEMS),
    )


if __name__ == "__main__":
    inventory(False)
    inventory(True)
