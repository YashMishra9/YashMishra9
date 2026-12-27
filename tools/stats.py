"""Draw a campsite scoreboard from public GitHub metrics."""

import json
import subprocess
import sys
from collections import Counter
from itertools import groupby
from pathlib import Path
from xml.sax.saxutils import escape

from covers import LETTERS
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
    pine,
    rect,
    rng,
    roll,
    save,
    sprite,
    star,
    stars,
)
from inventory import pixel, textline

LETTERS.update(
    {
        "0": "0e11131519110e",
        "1": "040c040404040e",
        "2": "0e11010204081f",
        "3": "1e01010e01011e",
        "4": "02060a121f0202",
        "5": "1f10101e01011e",
        "6": "0e10101e11110e",
        "7": "1f010204080808",
        "8": "0e11110e11110e",
        "9": "0e11110f01010e",
        ",": "00000000000408",
    }
)
QUERY = """
query($after:String){
  user(login:"YashMishra9"){
    repositories(first:50,after:$after,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){
      pageInfo{hasNextPage endCursor}
      nodes{ languages(first:100,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}} }
    }
    contributionsCollection{
      totalCommitContributions totalPullRequestContributions
      contributionCalendar{weeks{contributionDays{contributionCount}}}
    }
  }
}
"""


def data():
    if len(sys.argv) > 1:
        return json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    rows = []
    cursor = []
    while True:
        result = json.loads(
            subprocess.check_output(
                ["gh", "api", "graphql", "-f", "query=" + QUERY, *cursor]
            )
        )
        user = result["data"]["user"]
        repos = user["repositories"]
        rows.extend(repos["nodes"])
        page = repos["pageInfo"]
        if not page["hasNextPage"]:
            repos["nodes"] = rows
            return user
        cursor = ["-f", "after=" + page["endCursor"]]


def summarize(user):
    repos = user["repositories"]["nodes"]
    counts = Counter()
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            counts[edge["node"]["name"]] += edge["size"]
    c = user["contributionsCollection"]
    days = [
        day["contributionCount"] > 0
        for w in c["contributionCalendar"]["weeks"]
        for day in w["contributionDays"]
    ]
    if len(days) < 364 or not counts.total():
        raise ValueError("Missing GitHub activity or repository data")
    longest = max((sum(run) for active, run in groupby(days) if active), default=0)
    metrics = [
        ("Commits", c["totalCommitContributions"]),
        ("Pull requests", c["totalPullRequestContributions"]),
        ("Active days", sum(days)),
        ("Best streak", longest),
    ]
    ratios = [(name, n / counts.total()) for name, n in counts.most_common(5)]
    return metrics, ratios, len(repos)


def tent(x, y):
    group(f'transform="translate({x} {y})"')
    path("M-22 0L-5 -25H13L30 0Z", "471e41")
    path("M-20 0L-4 -23H12L27 0Z", "c04b54")
    path("M-20 0L-4 -23L10 0Z", "ffa754")
    path("M-14 0L-4 -18L5 0Z", "8b394b")
    anim("fade", 3.8, -1)
    path("M-13 0L-4 -16L4 0Z", "ffd66b")
    end()
    path("M-5 -20L-6 0H-9Z", "713846")
    path("M-27 0L-4 -26L-25 0ZM12 -24L33 0H31Z", "ffda86")
    path("M2 -20H12L20 -6H10Z", "ef6959")
    end()


def campfire(x, y):
    group(f'transform="translate({x} {y})"')
    oval(0, -9, 28, 28, "@glow")
    for offset, color, h in [
        (-5, "f94244", 9),
        (4, "ff6749", 12),
        (-1, "ff963a", 16),
        (0, "fff578", 8),
    ]:
        group(f'transform="translate({offset} 0)"')
        anim("thrust", 0.52 + h * 0.017, -h / 10, origin="0px 0px")
        path(f"M-4 0v-5h2v-{h - 5}h2v3h2v{h - 7}h2v4z", color)
        end()
        end()
    for j in range(9):
        anim("ember", round(1.6 + j * 0.12, 2), -j * 0.5)
        rect(roll(-6, 5), roll(-15, -6), 1, 1, "ffda77")
        end()
    path(box(-8, 0, 16, 3) + box(-5, 3, 11, 1), "6a2b40")
    path(box(-7, 0, 5) + box(2, 1, 4), "ff743f")
    end()


def camp(w, h):
    # Tents and fire sit below the data. The top of the trees stays clear of the labels.
    gradient("night", ["211a4a", "1b1947", "342563", "864080", "ff9166"])
    gradient("violet", ["100d2d", "211a4a"])
    rect(0, 0, w, h - 66, "@violet")
    rect(0, h - 66, w, 66, "@night")
    lights()
    group(f'transform="translate(0 {h - 62})"')
    stars(w, 39, 90 if w == 480 else 46, ["ffd7c8", "e9dafa", "f1e0ff"])
    anim("comet", 9, -0.2, "linear", cls="meteor")
    path(f"M{w - 90} 8l32 -13 -30 14z", "ffcfde")
    end()
    end()
    oval(w - 46, h - 35, 18, 18, "@halo")
    disc(w - 46, h - 35, 8, "fff3bb")
    disc(w - 43, h - 38, 7, "442565")
    for k, c in enumerate(["472860", "281a49", "120f2e"]):
        for x in range(0, w + 1, 6 + k * 2):
            pine(x, h - 11 + k * 5, roll(9, 24) + max(0, 15 - min(x, w - x) // 2), c)
    rect(0, h - 12, w, 12, "100d26")
    mid = w // 2
    oval(mid, h - 12, 68, 8, "@halo")
    tent(mid - 37, h - 12)
    campfire(mid + 8, h - 13)
    group(f'transform="translate({mid + 27} {h - 30})"')
    anim("bob", 2.7)
    sprite(
        0,
        0,
        [
            "...rrrrr...",
            "..orrrrrr..",
            ".oorrdddd..",
            ".aaddddddd.",
            "..addddddd.",
            "..aadddddd.",
            "..orrrrrr..",
            "..robbbbbb.",
            "..obbdddbb.",
            ".obbbddddb.",
            "obbbdddddb.",
            "bbbddddddb.",
        ],
        {"r": "ff4545", "a": "ffd38c", "b": "4b2954", "d": "15112e", "o": "ff956b"},
    )
    end()
    path("M-4 10h9v5h-5v4h-5z", "1c1333")
    path("M-1 12h25v4H-1Z", "43203b")
    rect(-1, 12, 20, 1, "974353")
    sprite(
        13,
        3,
        [
            "x....x",
            "xxxxxx",
            "xxxxxx",
            "oxxoxx",
            "xxxxxx",
            ".xxxx.",
            "xxxxxx",
            "xxxxxx",
            "xxxxxx",
        ],
        {"x": "100d26", "o": "ffd080"},
    )
    end()
    for j in range(20):
        anim("fade", roll(2, 5), -j * 0.8)
        x = roll(5, w - 5)
        if abs(mid - x) > 62:
            rect(x, h - roll(3, 18), 1, 1, "ffd180")
        end()


def badge(i, x, y, c):
    group(f'transform="translate({x} {y})"')
    anim("bob", 2.4 + i * 0.34, -i * 0.7)
    if i == 0:
        rect(-9, -1, 19, 3, c)
        disc(0, 0, 5, c)
        disc(0, 0, 3, "1b1940")
    elif i == 1:
        path(
            box(-6, -4, 2, 10) + box(4, -4, 2, 9) + box(0, -5, 5, 2) + "M-3 -4l4 -4v8z",
            c,
        )
        for u, v in [(-5, -5), (-5, 5), (5, 5)]:
            disc(u, v, 2, c)
            rect(u, v, 1, 1, "211846")
    elif i == 2:
        path(box(-7, -5, 15, 13) + box(-4, -7, 2, 4) + box(3, -7, 2, 4), c)
        rect(-5, -1, 11, 7, "201541")
        path(
            box(-4, 0, 2, 2)
            + box(-1, 0, 2, 2)
            + box(2, 0, 2, 2)
            + box(-4, 3, 2, 2)
            + box(-1, 3, 2, 2),
            c,
        )
    else:
        path("M-7 5V-2H-5V-5L-2 -1V-9L4 -4V0L6 -3L8 3L4 8H-4Z", c)
        path("M-3 7v-4h2v-4l4 5v3z", "ffe497")
    end()
    end()


def score(metrics):
    pixel("PAST YEAR", 14, 12, "ffcd8c", 1.2)
    rect(87, 16, 132, 1, "504075")
    star(222, 16, "ffcd8c", 2)
    for i, (name, n) in enumerate(metrics):
        x = 14 + i % 2 * 110
        y = 34 + i // 2 * 42
        c = ["ffce72", "d5a5ff", "6aead3", "ff796c"][i]
        badge(i, x + 9, y + 6, c)
        pixel(f"{n:,}", x + 25, y, c, 1.96)
        textline(name + (" (days)" if i == 3 else ""), x + 25, y + 28, 9.4)


def languages(ratios, repo_count):
    pixel("TOP LANGUAGES", 14, 12, "89f2da", 1.2)
    textline(f"{repo_count} public repos", 226, 20, 8.8, "e2ceff", "end")
    for i, (name, ratio) in enumerate(ratios):
        y = 31 + i * 16
        c = ["6cf5da", "94b8ff", "f8a0cf", "ffce76", "b797ff"][i]
        textline(escape(name), 14, y + 8, 9.4)
        textline(f"{ratio:.1%}", 226, y + 8, 9.2, c, "end")
        rect(78, y + 1, 108, 7, "423260")
        length = max(1, round(108 * ratio))
        emit(
            f'<clipPath id="bar{i}"><rect x="78" y="{y + 1}" width="{length}" height="7"/></clipPath>'
        )
        group(f'clip-path="url(#bar{i})"')
        rect(78, y + 1, length, 7, c)
        rect(78, y + 1, length, 1, "fff8ed", 'opacity=".5"')
        anim("pulse", 3.7, -i * 0.54, "linear", cls="shine")
        rect(78, y + 1, 5, 7, "fff", 'opacity=".64"')
        end()
        end()
        path("".join(box(x, y + 1, 1, 7) for x in range(83, 186, 6)), "1d173d")


def build(metrics, ratios, repos, mobile):
    rng.seed(17)
    w, h = (240, 288) if mobile else (480, 174)
    camp(w, h)
    score(metrics)
    group('transform="translate(0 114)"' if mobile else 'transform="translate(240 0)"')
    languages(ratios, repos)
    end()
    desc = (
        ", ".join(f"{name}: {n}" for name, n in metrics)
        + ". Language share by bytes: "
        + ", ".join(f"{name} {r:.1%}" for name, r in ratios)
    )
    save(
        "../dist/stats" + ("-mobile" if mobile else ""),
        w,
        h,
        "GitHub activity at the campsite",
        escape(desc),
    )


if __name__ == "__main__":
    summary = summarize(data())
    print(summary)
    build(*summary, False)
    build(*summary, True)
