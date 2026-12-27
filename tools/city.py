"""Turn the public contribution calendar into a procedural, animated city."""

import json
import subprocess
import sys
from datetime import date
from math import log1p
from pathlib import Path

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

QUERY = """
query {
  user(login: "YashMishra9") {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def calendar():
    if len(sys.argv) > 1:
        return json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    raw = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + QUERY])
    return json.loads(raw)["data"]["user"]["contributionsCollection"][
        "contributionCalendar"
    ]


def skyline(data):
    weeks = [w["contributionDays"] for w in data["weeks"]]
    totals = [sum(day["contributionCount"] for day in week) for week in weeks]
    # Count the same days we plot. A viewer's aggregate may include private activity.
    days = sum(map(len, weeks))
    print(f"Received {days} dates in {len(weeks)} weeks")
    if not 52 <= len(weeks) <= 54 or days < 364:
        raise ValueError("Incomplete GitHub calendar")
    start = date.fromisoformat(weeks[0][0]["date"])
    stop = date.fromisoformat(weeks[-1][-1]["date"])
    dates = f"{start:%b %Y} – {stop:%b %Y}"
    title = f"{sum(totals):,} contributions"
    width = 9 * len(weeks)
    rng.seed(199)
    gradient("sky", ["0c1037", "282568", "644393", "e96485", "ff9c69"])
    rect(0, 0, width, 99, "@sky")
    lights()
    stars(width, 68, 114, ["eee2ff", "ffbda2", "cec4ff"])
    gradient("moon", ["fff5d3/.8", "de96f9/.22", "9284ff/0"], True)
    oval(width - 43, 23, 27, 27, "@moon")
    disc(width - 43, 23, 11, "fff5da")
    path(box(width - 53, 26, 14) + box(width - 44, 30, 21), "ebc1e7")
    for x, y, s, delay in [(393, 4, 9, -4), (252, 1, 13, -1)]:
        anim("comet", s, delay, "linear", cls="meteor")
        path(f"M{x} {y}l31 -12 -29 14z", "ffdbed")
        star(x, y + 1, r=1)
        end()
    # Distant hills and antennas in the haze.
    for i, c in enumerate(["764485", "452e70"]):
        for x in range(0, width, 5):
            h = roll(7, 25) - 6 * i
            rect(x, 94 - h, 5, h + 2, c)
            if roll(0, 2) == 0:
                rect(x + 2, 90 - h, 1, 4, c)
    peak = max(1, max(totals))
    for j, total in enumerate(totals):
        x = j * 9
        h = 5 + round(66 * log1p(total) / log1p(peak))
        y = 95 - h
        ink = pick(["15183e", "131232", "1e1841", "231b48"])
        rect(x, y, 9, h, ink)
        rect(x + 7, y, 2, h, "0e102d")
        rect(x, y, 8, 1, "915287")
        if h > 23:
            rect(x + 2, y - 2, 4, 2, ink)
            if j % 3 == 0 or h > 49:
                rect(x + 3, y - 7, 1, 6, ink)
                anim("fade", 3, -j * 0.3)
                rect(x + 3, y - 7, 1, 1, "ff665f")
                end()
        for row in range(y + 3, 93, 3):
            for col in (x + 1, x + 4):
                color = pick(
                    ["ffdd93", "f77c6b", "ffb873", "b497ef", "5952a4", "363063"]
                )
                twinkle = roll(0, 6) == 0
                if twinkle:
                    anim("fade", roll(3, 7), -j * 0.47)
                rect(col, row, 2, 1, color)
                if twinkle:
                    end()
    gradient("water", ["291d53", "12132f"])
    rect(0, 95, width, 21, "@water")
    for i in range(5):
        anim("wave", 2 + i * 0.7, -i * 0.89)
        for c in ["69448a", "cc6694", "ffb463"]:
            path(
                "".join(
                    box(roll(0, width), roll(96, 111), roll(1, 8)) for _ in range(22)
                ),
                c,
                'opacity=".72"',
            )
        end()
    group(
        'font-family="ui-monospace,Consolas,monospace" shape-rendering="geometricPrecision" stroke="#13133c" stroke-width="2" paint-order="stroke"'
    )
    emit(
        f'<text x="12" y="24" font-weight="bold" font-size="14" fill="#fff3d6">{title}</text>'
    )
    emit(f'<text x="12" y="38" font-size="9" fill="#dfc8ff">{dates}</text>')
    end()
    save(
        "../dist/city",
        width,
        116,
        title + " · " + dates,
        "Each foreground tower represents one week, oldest on the left. Height uses a logarithmic scale.",
    )


if __name__ == "__main__":
    skyline(calendar())
