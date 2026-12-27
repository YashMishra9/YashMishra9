"""Illustrated, linked project covers for the profile."""

from math import sin

from draw import (
    anim,
    box,
    disc,
    emit,
    end,
    gradient,
    group,
    lights,
    oval,
    path,
    pick,
    rect,
    rng,
    roll,
    save,
    star,
    stars,
)

# Five-column glyphs, one hexadecimal number per scanline.
LETTERS = {
    "A": "0e11111f111111",
    "B": "1e11111e11111e",
    "C": "0f10101010100f",
    "D": "1e11111111111e",
    "E": "1f10101e10101f",
    "F": "1f10101e101010",
    "G": "0f10101311110f",
    "H": "1111111f111111",
    "I": "1f04040404041f",
    "J": "0702020212120c",
    "K": "11121418141211",
    "L": "1010101010101f",
    "M": "111b1515111111",
    "N": "11191513111111",
    "O": "0e11111111110e",
    "P": "1e11111e101010",
    "Q": "0e11111115120d",
    "R": "1e11111e141211",
    "S": "0f10100e01011e",
    "T": "1f040404040404",
    "U": "1111111111110e",
    "V": "11111111110a04",
    "W": "11111115151b11",
    "X": "11110a040a1111",
    "Y": "11110a04040404",
    "Z": "1f01020408101f",
    "-": "0000001f000000",
    " ": "00000000000000",
}


def label(title):
    gradient("caption", ["0c0c27/0", "0c0c27/.93", "0c0c27"])
    rect(0, 89, 208, 40, "@caption")
    x = 105 - len(title) * 6
    d = ""
    for ch in title:
        for j, row in enumerate(bytes.fromhex(LETTERS[ch])):
            for i in range(5):
                if row & (16 >> i):
                    d += box(x + i * 2, 104 + j * 2, 2, 2)
        x += 12
    path(d, "fff4e1")


def cover(colors):
    gradient("sky", colors)
    rect(0, 0, 208, 128, "@sky")
    stars(208, 78, 70, ["ffedff", "cecbff", "fee2cc"])
    lights()


def reverie():
    cover(["281957", "ad468f", "fc786d", "ffb768"])
    # The two banks of the equalizer have different beat patterns.
    for i in range(52):
        x = i * 4
        anim("meter", roll(5, 15) / 10, -i * 0.37, origin=f"{x}px 64px")
        h = roll(6, 33)
        rect(x, 64 - h, 2, h * 2, "ffcf91", 'opacity=".8"')
        rect(x, 64 - h, 2, 3, "fff3d2")
        end()
    oval(104, 54, 66, 64, "@glow")
    disc(104, 54, 43, "ffe3a2")
    disc(104, 54, 42, "311936")
    disc(104, 54, 40, "100d2b")
    group('shape-rendering="geometricPrecision"')
    for i in range(20, 41, 3):
        emit(
            f'<circle cx="104" cy="54" r="{i}" stroke="#382350" stroke-width=".9" fill="none"/>'
        )
    anim("spin", 7, 0, "linear", origin="104px 54px")
    for angle in (0, 180):
        group(f'transform="rotate({angle} 104 54)"')
        path("M104 54L73 29Q81 19 95 15Z", "ac81f1", 'opacity=".38"')
        path("M104 54L71 32L74 28Z", "ffc7b4", 'opacity=".7"')
        end()
    disc(104, 54, 16, "ec527b")
    disc(104, 54, 12, "ff996b")
    disc(104, 54, 4, "2c1742")
    disc(104, 54, 2, "ffdfaa")
    star(105, 46, r=3)
    end()
    end()
    for x, y in [(59, 35), (140, 77), (155, 25)]:
        anim("fade", 2.3, -x * 0.1)
        star(x, y, r=5)
        end()
    label("REVERIE")
    save(
        "reverie",
        208,
        128,
        "Reverie",
        "A vinyl record turns between pulsing bars of light.",
    )


def dhara():
    cover(["101434", "16446c", "56ccca", "65c79a"])
    gradient("aqua", ["a1ffdb", "4af5eb/.42", "38ceea/0"], True)
    oval(103, 91, 152, 54, "@aqua")
    # Curved horizon, coastlines and elevation terraces.
    for x in range(208):
        y = round(72 + (x - 104) ** 2 / 490)
        rect(x, y, 1, 128 - y, "176094")
        rect(x, y, 1, 2, "abfff1")
        rect(x, y + 2, 1, 2, "4edde5")
        d = round(4 * sin(x * 0.12) + 3 * sin(x * 0.056) + sin(x * 0.65))
        for k, col in enumerate(["23beba", "277f82", "135468", "173751"]):
            h = y + 9 + d + k * 4
            rect(x, h, 1, 128 - h, col)
    anim("drift", 4, -2, "ease-in-out alternate")
    path("M104 47L73 94Q104 103 135 94Z", "83fff5", 'opacity=".28"')
    path("M104 47L73 94H76ZM104 47L135 94H132Z", "82fff5")
    for i in range(3):
        anim("fade", 2, -0.6 * i)
        emit(
            f'<ellipse cx="104" cy="94" rx="{12 + i * 10}" ry="{3 + i * 2}" stroke="#abffda" fill="none"/>'
        )
        end()
    end()
    anim("float", 6, -1)
    group('transform="rotate(-22 104 40)"')
    rect(58, 38, 92, 4, "ffb461")
    for x in (52, 120):
        rect(x, 28, 36, 24, "9beeff")
        for i in range(4):
            for j in range(3):
                rect(
                    x + 1 + i * 9,
                    29 + j * 8,
                    8,
                    7,
                    pick(["363580", "354fa2", "2069aa", "224987"]),
                )
    rect(93, 28, 22, 25, "cb744f")
    rect(93, 28, 18, 22, "ffce6c")
    rect(93, 28, 6, 22, "ffedab")
    rect(97, 23, 14, 5, "c6eeff")
    rect(101, 19, 6, 4, "ee9172")
    rect(100, 53, 8, 7, "482764")
    path("M90 64h28l-7 -7H97Z", "c3e7ff")
    rect(93, 64, 22, 2, "5fb1e0")
    rect(102, 65, 4, 3, "ff9f44")
    end()
    end()
    label("DHARA-DRISHTI")
    save("dhara", 208, 128, "Dhara-Drishti", "A satellite scans a turquoise coastline.")


def network():
    cover(["22143c", "592352", "a33c56", "d15946"])
    gradient("beam", ["ffcc72", "ff8356/.48", "ff4d59/0"], True)
    pts = [
        (2, 24),
        (24, 12),
        (32, 44),
        (49, 90),
        (61, 27),
        (71, 71),
        (96, 44),
        (110, 18),
        (106, 74),
        (141, 31),
        (145, 62),
        (178, 15),
        (176, 48),
        (167, 87),
        (205, 75),
        (208, 18),
        (7, 78),
    ]
    edges = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 4),
        (2, 4),
        (2, 5),
        (2, 3),
        (4, 6),
        (5, 6),
        (5, 8),
        (4, 7),
        (6, 7),
        (6, 8),
        (6, 9),
        (6, 10),
        (7, 9),
        (8, 10),
        (9, 10),
        (10, 13),
        (10, 12),
        (11, 12),
        (9, 11),
        (9, 12),
        (12, 13),
        (12, 14),
        (11, 15),
        (12, 15),
        (3, 16),
        (2, 16),
        (3, 5),
        (3, 8),
        (13, 14),
    ]
    for i, j in edges:
        x, y = pts[i]
        a, b = pts[j]
        emit(
            f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="#ff9c91" opacity=".6" shape-rendering="geometricPrecision"/>'
        )
    for i, (x, y) in enumerate(pts):
        anim("fade", roll(2, 4), -i * 0.86)
        oval(x, y, 12, 12, "@beam")
        end()
        disc(x, y, 3, "ff7566")
        disc(x, y, 1, "ffefae")
    anim("float", 5, -2)
    group('shape-rendering="geometricPrecision"')
    for w, c in [(17, "201330"), (11, "ff9764"), (6, "923150")]:
        emit(
            f'<path d="M116 67L145 96" stroke="#{c}" stroke-width="{w}" stroke-linecap="round"/>'
        )
    for r, w, c in [(30, 10, "261433"), (30, 6, "ff9c6d"), (31, 2, "ffe3ad")]:
        emit(
            f'<circle cx="95" cy="46" r="{r}" fill="none" stroke-width="{w}" stroke="#{c}"/>'
        )
    oval(95, 46, 25, 25, "@beam")
    end()
    path("M76 46h-3v-7h2v-4h3v-3h4v-3h5v3h-4v3h-3v4h-3z", "fff1cd")
    disc(95, 46, 7, "961f50")
    disc(95, 46, 4, "ffca6c")
    disc(95, 46, 2, "fff6d5")
    end()
    label("CRIMINAL NETWORK")
    save(
        "network",
        208,
        128,
        "Criminal Network",
        "A magnifier follows connections through a graph of synthetic cases.",
    )


def pier_cat():
    cover(["171338", "392064", "8c4488", "ef736b"])
    rect(0, 74, 208, 18, "1c1337")
    rect(0, 74, 208, 2, "ec936b")
    for i in range(18):
        rect(roll(0, 208), roll(77, 90), roll(2, 16), 1, "432046")
    ink = "100f29"
    # Tail peeking out behind the laptop.
    anim("flick", 3.4, origin="133px 69px")
    path(
        "M124 70h18V58h4V46h-3v-5h-7v4h-4v10h-6V43h3v-6h4v-3h12v4h5v5h3v18h-3v10h-5v4h-21z",
        ink,
    )
    end()
    anim("bob", 2.4)
    path("M78 63V26h4v3h4v3h5v4h23v-4h5v-3h4v-3h4v18h3v18h-3v7H81v-6Z", ink)
    path("M82 34h3v3h4v3h-7zM123 34h-3v3h-4v3h7z", "f27591")
    for x in (88, 111):
        path(box(x, 49, 3, 3) + box(x + 3, 46, 5, 3) + box(x + 8, 49, 3, 3), "ffe897")
        rect(x - 1, 54, 7, 2, "db5a81")
    path(box(102, 52, 4, 2) + box(103, 54, 2, 1), "ffae8c")
    end()
    path("M70 57h65l-4 20H75Z", "b790d8")
    path("M71 59h62l-4 18H76Z", "443979")
    rect(73, 76, 60, 2, "afa0eb")
    star(103, 68, r=4)
    for x, y in ((69, 29), (99, 12), (131, 17)):
        anim("float", 3, -x / 10)
        anim("fade", 2.8, -x / 20)
        path(
            f"M{x} {y}h4v2h2v-2h4v2h2v4h-2v2h-2v2h-2v2h-2v-2h-2v-2h-2v-2h-2v-4h2z",
            "ff6a91",
        )
        rect(x, y + 2, 2, 2, "ffd2b3")
        end()
        end()
    save(
        "cat",
        208,
        90,
        "You found the cat!",
        "The cat smiles behind a laptop while pink hearts float above its head.",
    )


if __name__ == "__main__":
    rng.seed(39)
    reverie()
    dhara()
    network()
    pier_cat()
