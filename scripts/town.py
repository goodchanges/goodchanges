"""Draw the contribution town shown at the top of the profile.

Every day of the past year is one plot on the hill. A day with contributions
gets a house, and busier days get taller houses. The night version is shown to
visitors in dark mode and the day version to visitors in light mode.

Usage:
    python scripts/town.py                 fetch data (GITHUB_TOKEN is for the backup)
    python scripts/town.py calendar.json   use a saved GraphQL response

Only the Python standard library is needed.
"""

import json
import math
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

LOGIN = os.environ.get("PROFILE_LOGIN", "goodchanges")
INDIA = timezone(timedelta(hours=5, minutes=30))
OUT = Path(__file__).resolve().parent.parent / "art"

QUERY = """query($login:String!){user(login:$login){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{
date contributionCount weekday}}}}}}"""

WIDTH, HEIGHT = 1200, 610
ORIGIN = (74, 520)      # back corner of the first week
WEEK = (18.6, -5.2)     # one step along the year, uphill
DAY = (10.4, 8.2)       # one step from Sunday to Saturday, towards the viewer
STOREY = 11

NIGHT = {
    "sky": ("#14173b", "#2d2960", "#5b3a6e"),
    "far": "#262553", "hill": "#1c1d45", "plot": "#25264f", "lane": "#191a3e",
    "paint": ["#2b6f7d", "#97486f", "#a87539", "#5a7f55", "#6d62a3", "#94503f"],
    "roof": 0.24, "front": 0.0, "side": -0.34,
    "bulb": "#ffc861", "tube": "#dcf0ff", "dark": "#15173a",
    "tank": "#0e102b", "leaf": "#2f5a4c", "trunk": "#3b3350",
    "sign": "#fff0cf", "sign_off": "#4a4680", "frame": "#3d3a70",
    "text": "#f3ecff", "soft": "#b9b2dc",
}
DAY_THEME = {
    "sky": ("#a9d6ea", "#cfe8f0", "#eef6f2"),
    "far": "#b5cfc0", "hill": "#a8c58a", "plot": "#9dbb7e", "lane": "#b4ce97",
    "paint": ["#3fa3ad", "#dc6f98", "#eda847", "#82b765", "#9a8bd6", "#d56f55"],
    "roof": 0.42, "front": 0.0, "side": -0.2,
    "bulb": "#2f3a63", "tube": "#49598a", "dark": "#6d7a9c",
    "tank": "#262b45", "leaf": "#4e8a4c", "trunk": "#8a6a4c",
    "sign": "#2a2d6b", "sign_off": "#2a2d6b", "frame": "#7f97ae",
    "text": "#1f2a44", "soft": "#33472f",
}

# A single-stroke alphabet drawn for the sign: (advance width, path).
# The baseline is y=0, capitals are 78 tall and small letters 50.
LETTERS = {
    "A": (58, "M0 0L29-78L58 0M10-27H48"),
    "K": (46, "M0 0V-78M44-78L0-31M15-47L46 0"),
    "V": (56, "M0-78L28 0L56-78"),
    "a": (42, "M42-25A21 25 0 1 1 0-25A21 25 0 1 1 42-25M42-50V0"),
    "e": (42, "M0-26H42A21 25 0 1 0 37-9"),
    "h": (42, "M0 0V-78M0-29A21 21 0 0 1 42-29V0"),
    "m": (68, "M0 0V-50M0-33A17 17 0 0 1 34-33V0M34-33A17 17 0 0 1 68-33V0"),
    "r": (24, "M0 0V-50M0-30A20 20 0 0 1 20-50H24"),
    "s": (34, "M32-41C29-47 25-50 17-50C8-50 2-45 2-38C2-30 9-28 17-26"
              "C26-24 34-21 34-12C34-4 26 0 17 0C8 0 2-4 0-11"),
    "u": (42, "M0-50V-21A21 21 0 0 0 42-21V-50M42-50V0"),
    "y": (42, "M0-50V-21A21 21 0 0 0 42-21V-50M42-50V4A20 20 0 0 1 22 24H8"),
}


def fetch(request):
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def parse_days(html):
    """Return {date: contributions} for every day drawn on a GitHub graph."""
    dates = {}
    for cell in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        found = dict(re.findall(r'(id|data-date)="([^"]+)"', cell))
        if len(found) == 2:
            dates[found["id"]] = found["data-date"]
    counts = {}
    for cell, label in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)<', html):
        number = re.match(r"\s*(?:No|([\d,]+)) contribution", label)
        if cell in dates and number:
            counts[dates[cell]] = int((number[1] or "0").replace(",", ""))
    if not counts or len(counts) != len(dates):
        raise ValueError(f"unexpected page: {len(counts)} of {len(dates)} days read")
    return counts


def parse_public_graph(html, today=None, today_html=""):
    """Read the graph GitHub shows on the profile, in the shape of the API reply.

    The graph ends on today's date in UTC. India is 5.5 hours ahead, so pass
    today's date there and a page that includes it to add the missing day.
    """
    headline = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    counts = parse_days(html)
    if not headline or len(counts) < 350:
        raise ValueError(f"unexpected page: only {len(counts)} days")
    total = int(headline[1].replace(",", ""))
    if today and today not in counts:
        counts[today] = parse_days(today_html).get(today, 0)
        total += counts[today]

    weeks = []
    for day in sorted(counts):
        entry = {"date": day, "contributionCount": counts[day]}
        if not weeks or weekday(entry) == 0:
            weeks.append({"contributionDays": []})
        weeks[-1]["contributionDays"].append(entry)
    return {"totalContributions": total, "weeks": weeks}


def parse_api_reply(text):
    payload = json.loads(text)
    if payload.get("errors"):
        raise SystemExit(f"GitHub returned an error: {payload['errors']}")
    calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    if not calendar["weeks"]:
        raise SystemExit("GitHub returned an empty calendar, keeping the old art")
    return calendar


def load_calendar():
    if len(sys.argv) > 1:
        return parse_api_reply(Path(sys.argv[1]).read_text(encoding="utf-8"))
    # The API can report a slightly different total from the graph on the
    # profile page, so use the graph itself and keep the API as a backup.
    page = f"https://github.com/users/{LOGIN}/contributions"
    headers = {"User-Agent": "profile-town"}
    today = datetime.now(INDIA).date().isoformat()
    try:
        return parse_public_graph(
            fetch(urllib.request.Request(page, headers=headers)),
            today,
            fetch(urllib.request.Request(f"{page}?to={today}", headers=headers)),
        )
    except (OSError, ValueError) as problem:
        print(f"Could not read the public graph ({problem}), using the API")
    return parse_api_reply(fetch(urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "User-Agent": "profile-town",
        },
    )))


def chance(date, salt):
    """A repeatable 0..1 value, so a house looks the same every night."""
    value = 2166136261
    for char in f"{date}/{salt}":
        value = ((value ^ ord(char)) * 16777619) & 0xFFFFFFFF
    value ^= value >> 15
    value = (value * 2246822519) & 0xFFFFFFFF
    return ((value ^ (value >> 13)) & 0xFFFFFF) / 0x1000000


def shade(color, amount):
    target = 255 if amount > 0 else 0
    channels = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(c + (target - c) * abs(amount)):02x}" for c in channels)


def num(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def path(points):
    return "M" + "L".join(f"{num(x)} {num(y)}" for x, y in points) + "Z"


def ground(week, day):
    return (ORIGIN[0] + week * WEEK[0] + day * DAY[0],
            ORIGIN[1] + week * WEEK[1] + day * DAY[1])


def palm(x, y, theme, date):
    lean = 3 if chance(date, "lean") > 0.5 else -3
    top = y - 17 - 6 * chance(date, "tall")
    fronds = "".join(
        f"M{num(x + lean)} {num(top)}q{dx} {dy} {ex} {ey}"
        for dx, dy, ex, ey in ((-5, -6, -10, 0), (5, -6, 10, 0), (-4, -1, -8, 6), (4, -1, 8, 6))
    )
    return (f'<path d="M{num(x)} {num(y)}Q{num(x)} {num(y - 9)} {num(x + lean)} {num(top)}" '
            f'stroke="{theme["trunk"]}" stroke-width="1.8" fill="none"/>'
            f'<path d="{fronds}" stroke="{theme["leaf"]}" stroke-width="2.4" fill="none"/>')


def house(week, day, date, count, theme, night):
    storeys = 1 + int(1.9 * math.log(count))
    height = storeys * STOREY + 3
    m = 0.1
    back = ground(week + m, day + m)
    left = ground(week + m, day + 1 - m)
    front = ground(week + 1 - m, day + 1 - m)
    right = ground(week + 1 - m, day + m)

    def up(point, by=height):
        return point[0], point[1] - by

    paint = theme["paint"][int(chance(date, "paint") * len(theme["paint"]))]
    parts = [
        f'<path d="{path([back, left, up(left), up(back)])}" fill="{shade(paint, theme["side"])}"/>',
        f'<path d="{path([left, front, up(front), up(left)])}" fill="{paint}"/>',
        f'<path d="{path([up(back), up(left), up(front), up(right)])}" fill="{shade(paint, theme["roof"])}"/>',
    ]

    lit = {"bulb": [], "tube": [], "dark": []}

    def window(a, b, start, end, floor, key):
        def at(t, z):
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - z
        low = floor * STOREY + 3.6
        lit[key].append(path([at(start, low), at(end, low), at(end, low + 5.4), at(start, low + 5.4)]))

    for floor in range(storeys):
        for slot, (a, b, start, end) in enumerate((
            (left, front, 0.14, 0.42), (left, front, 0.58, 0.86), (back, left, 0.3, 0.72),
        )):
            roll = chance(date, f"window{floor}{slot}")
            key = "dark" if roll < 0.2 else "tube" if roll < 0.45 else "bulb"
            # Every house has someone home.
            if floor == 0 and slot == 0 and key == "dark":
                key = "bulb"
            window(a, b, start, end, floor, key)

    if lit["dark"]:
        parts.append(f'<path d="{"".join(lit["dark"])}" fill="{theme["dark"]}"/>')
    lights = "".join(f'<path d="{"".join(lit[k])}" fill="{theme[k]}"/>' for k in ("bulb", "tube") if lit[k])
    if night:
        delay = 1.1 + week * 0.06 + chance(date, "delay") * 0.5
        lights = f'<g class="w" style="animation-delay:{num(delay)}s">{lights}</g>'
    parts.append(lights)

    if storeys > 1 and chance(date, "tank") < 0.45:
        cx = (back[0] + front[0]) / 2 + 2
        cy = (back[1] + front[1]) / 2 - height
        parts.append(
            f'<path d="M{num(cx - 3.4)} {num(cy - 6)}v5.4a3.4 1.6 0 0 0 6.8 0v-5.4z" fill="{theme["tank"]}"/>'
            f'<ellipse cx="{num(cx)}" cy="{num(cy - 6)}" rx="3.4" ry="1.6" fill="{shade(theme["tank"], 0.2)}"/>')
    return "".join(parts), up(((back[0] + front[0]) / 2, (back[1] + front[1]) / 2))


def lettering(text, x, y, scale, gap=16):
    """Return one (path, transform) pair per letter."""
    placed = []
    for char in text:
        if char == " ":
            x += 30 * scale
            continue
        advance, outline = LETTERS[char]
        placed.append((outline, f"translate({num(x)} {num(y)}) scale({scale})"))
        x += (advance + gap) * scale
    return placed, x - gap * scale


def draw(calendar, theme, night):
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    total = calendar["totalContributions"]
    active = sum(d["contributionCount"] > 0 for d in days)

    slope = WEEK[1] / WEEK[0]
    crest = [(x, ORIGIN[1] - 14 + (x - ORIGIN[0]) * slope + 5 * math.sin(x / 90)) for x in range(-20, WIDTH + 41, 20)]
    hill = path([*crest, (WIDTH + 20, HEIGHT), (-20, HEIGHT)])

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="t">',
        f'<title id="t">Ayush Kumar Verma. A hillside town with one plot for each day of the past year: '
        f'{total} contributions on {active} days.</title>',
        "<style>"
        "text{font-family:ui-rounded,'Segoe UI',system-ui,-apple-system,Roboto,sans-serif}"
        ".w{animation:on .45s steps(2) both}"
        ".s{animation:buzz .7s linear both}"
        ".k{animation:sway 5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:0 100%}"
        "@keyframes on{from{opacity:0}}"
        "@keyframes buzz{0%{opacity:0}18%{opacity:.9}26%{opacity:.15}48%{opacity:.15}56%{opacity:1}64%{opacity:.4}74%{opacity:1}}"
        "@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(6deg)}}"
        "@media(prefers-reduced-motion:reduce){.w,.s,.k{animation:none}}"
        "</style>",
        "<defs>"
        f'<linearGradient id="sky" x2=".25" y2="1"><stop stop-color="{theme["sky"][0]}"/>'
        f'<stop offset=".5" stop-color="{theme["sky"][1]}"/><stop offset="1" stop-color="{theme["sky"][2]}"/></linearGradient>'
        f'<clipPath id="c"><rect width="{WIDTH}" height="{HEIGHT}" rx="14"/></clipPath>'
        '<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>'
        "</defs>",
        '<g clip-path="url(#c)">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sky)"/>',
    ]

    if night:
        stars = "".join(
            f"M{num(chance(i, 'x') * WIDTH)} {num(chance(i, 'y') * 330)}h.01" for i in range(70))
        out.append(f'<path d="{stars}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".45"/>')
        out.append('<path d="M1118 62a34 34 0 1 0 22 58a40 40 0 0 1-22-58z" fill="#fff3d6"/>')
    else:
        out.append('<circle cx="1112" cy="86" r="34" fill="#ffd45e"/>')

    # The rocky hills around Vellore.
    out.append(f'<path d="M-20 470C60 380 120 372 190 404C250 340 330 322 420 372C500 300 590 262 690 306'
               f'C780 214 860 190 950 232C1030 170 1120 150 1220 196V640H-20z" fill="{theme["far"]}"/>')
    out.append(f'<path d="{hill}" fill="{theme["hill"]}"/>')

    lane = [ground(-0.35, -0.35), ground(-0.35, 7.35), ground(len(weeks) + 0.35, 7.35), ground(len(weeks) + 0.35, -0.35)]
    out.append(f'<path d="{path(lane)}" fill="{theme["lane"]}"/>')

    plots, town, newest = [], [], None
    for week in reversed(range(len(weeks))):
        for entry in weeks[week]["contributionDays"]:
            day = weekday(entry)
            date, count = entry["date"], entry["contributionCount"]
            corners = [ground(week + a, day + b) for a, b in ((.08, .08), (.08, .92), (.92, .92), (.92, .08))]
            plots.append(path(corners))
            if count:
                art, roof = house(week, day, date, count, theme, night)
                town.append(art)
                if newest is None or date > newest[0]:
                    newest = (date, roof)
            elif chance(date, "tree") < 0.11:
                town.append(palm(*ground(week + .5, day + .6), theme, date))
    out.append(f'<path d="{"".join(plots)}" fill="{theme["plot"]}"/>')

    # The name, as a sign standing on the hill.
    first, end_first = lettering("Ayush", 70, 128, 1.04)
    second, end_second = lettering("Kumar Verma", 70, 244, 1.04)
    out.append(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke="{theme["sign_off"]}" stroke-width="11">')
    out += [f'<path d="{d}" transform="{t}"/>' for d, t in first + second]
    out.append("</g>")
    if night:
        letters = "".join(f'<path class="s" style="animation-delay:{num(.15 + i * .06)}s" d="{d}" transform="{t}"/>'
                          for i, (d, t) in enumerate(first + second))
        out.append(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
                   f'<g stroke="{theme["bulb"]}" stroke-width="14" opacity=".55" filter="url(#glow)">{letters}</g>'
                   f'<g stroke="{theme["sign"]}" stroke-width="9">{letters}</g></g>')

    out += town

    if not night and newest:
        x, y = newest[1]
        kx, ky = x - 120, max(y - 120, 40)
        out.append(f'<path d="M{num(x)} {num(y)}Q{num(x - 40)} {num(y - 30)} {num(kx)} {num(ky)}" fill="none" stroke="#41506f" stroke-width="1.2"/>'
                   f'<g class="k"><path d="M{num(kx)} {num(ky)}l-20-4l4-22l20 4z" fill="#e2527f"/>'
                   f'<path d="M{num(kx)} {num(ky)}l-16-26" stroke="#fff" stroke-width="1.6"/></g>')

    out.append(f'<g text-anchor="end"><text x="1144" y="526" font-size="38" font-weight="650" fill="{theme["text"]}">{total:,} contributions</text>'
               f'<text x="1144" y="564" font-size="25" fill="{theme["soft"]}">{active} {"days with the lights on" if night else "active days"}</text></g>')
    out.append("</g></svg>")
    return "".join(out)


def weekday(entry):
    if "weekday" in entry:
        return entry["weekday"]
    from datetime import date
    return (date.fromisoformat(entry["date"]).weekday() + 1) % 7


def main():
    calendar = load_calendar()
    OUT.mkdir(exist_ok=True)
    for name, theme, night in (("town-night", NIGHT, True), ("town-day", DAY_THEME, False)):
        target = OUT / f"{name}.svg"
        target.write_text(draw(calendar, theme, night), encoding="utf-8", newline="\n")
        print(f"{target.name}: {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
