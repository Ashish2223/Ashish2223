"""Build a dated GitHub snapshot with no third-party widgets or packages."""
import argparse
from collections import Counter
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

USER = "Ashish2223"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
BG, FG, BLUE, CYAN, LILAC = "#0D1117", "#C9D1D9", "#58A6FF", "#00D9FF", "#BD9CFF"


def get(url: str) -> str:
    request = Request(url, headers={"User-Agent": "profile-activity", "Accept-Language": "en"})
    with urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8")


class Calendar(HTMLParser):
    """Associate GitHub calendar cells with counts using their tooltip IDs."""

    def __init__(self):
        super().__init__()
        self.cells = {}
        self.counts = {}
        self.active = None

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == "td" and "data-date" in props:
            self.cells[props["id"]] = date.fromisoformat(props["data-date"])
        if tag == "tool-tip":
            self.active = props.get("for")

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.active = None

    def handle_data(self, data):
        if self.active:
            match = re.match(r"(No|[\d,]+) contributions?\b", data.strip())
            if match:
                raw = match[1].replace(",", "")
                self.counts[self.active] = 0 if raw == "No" else int(raw)


def read_days(html: str) -> dict[date, int]:
    parser = Calendar()
    parser.feed(html)
    days = {d: parser.counts[key] for key, d in parser.cells.items() if key in parser.counts}
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    if (not total or len(days) != len(parser.cells) or not 365 <= len(days) <= 371
            or (max(days) - min(days)).days + 1 != len(days)
            or int(total[1].replace(",", "")) != sum(days.values())):
        raise ValueError("Calendar incomplete or changed. Keep the last good snapshot.")
    return dict(sorted(days.items()))


def repositories() -> tuple[int, int, list[str]]:
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"
        batch = json.loads(get(url))
        repos.extend(r for r in batch if not r["private"] and not r["fork"])
        if len(batch) < 100:
            break
        page += 1
    languages = Counter()
    for repo in repos:
        if repo["name"].lower() == USER.lower() or not repo["language"]:
            continue
        name = quote(repo["name"], safe="")
        languages.update(json.loads(get(f"https://api.github.com/repos/{USER}/{name}/languages")))
    return len(repos), sum(r["stargazers_count"] for r in repos), [k for k, _ in languages.most_common(3)]


def streaks(counts) -> tuple[int, int]:
    current = longest = 0
    for count in counts:
        current = current + 1 if count else 0
        longest = max(current, longest)
    return current, longest


def text(x, y, label, color=FG, size=18, weight=500):
    return (f'<text x="{x}" y="{y}" font-weight="{weight}" fill="{color}" '
            f'font-size="{size}">{escape(str(label))}</text>\n')


def svg(w, h, title, body, background=BG):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="Segoe UI,Arial,sans-serif">\n'
            f'<title>{escape(title)}</title>\n'
            f'<rect width="{w}" height="{h}" rx="14" fill="{background}"/>\n{body}</svg>\n')


def metrics(days, stats, small=False) -> str:
    repos, stars, languages = stats
    current, longest = streaks(days.values())
    date_range = f'{min(days):%d %b %Y} – {max(days):%d %b %Y}'
    pairs = [(repos, "Public repos"), (stars, "Stars"), (sum(days.values()), "Contributions"),
             (sum(bool(n) for n in days.values()), "Active days"),
             (f"{current}d", "Current streak"), (f"{longest}d", "Best streak")]
    w, cols = (560, 3) if small else (1024, 6)
    body = text(26, 36, "GITHUB", BLUE, 17, 700) + text(126, 36, date_range, FG, 18)
    for i, (number, label) in enumerate(pairs):
        x, y = 26 + (w - 25) // cols * (i % cols), 94 + 90 * (i // cols)
        body += text(x, y, number, (CYAN, BLUE, LILAC)[i // 2], 40, 700)
        body += text(x, y + 28, label, FG, 20 if small else 18)
    y = 240 if small else 151
    body += f'<path d="M26 {y}H{w-26}" stroke="#334053"/>'
    body += text(26, y+34, "Top project languages by bytes", FG, 19)
    body += text(26 if small else 324, y+(66 if small else 34),
                 "   ·   ".join(languages) or "No languages detected", CYAN, 20, 600)
    description = ", ".join(f"{n} {label}" for n, label in pairs)
    return svg(w, y+(88 if small else 57), f"{date_range}. {description}. {', '.join(languages)}", body)


def snake(points: list, color: str) -> str:
    """A short segmented trail visits actual active days in chronological order."""
    if not points:
        return ""
    path = [(10, 78), *points, (1014, 78)]
    distance = [0]
    for (x, y), (xx, yy) in zip(path, path[1:]):
        distance.append(distance[-1] + max(1, abs(xx-x), abs(yy-y)))
    frames = "".join(f"{100*d/distance[-1]:.4f}%{{transform:translate({x}px,{y}px)}}"
                     for d, (x, y) in zip(distance, path))
    duration = max(14, distance[-1] // 75)
    css = (f"@keyframes follow{{{frames}}}"
           "@media(prefers-reduced-motion:no-preference){.part{visibility:visible;"
           f"animation:follow {duration}s linear infinite}}}}")
    dots = "".join(f'<circle r="{6-i*.5}" fill="{color}" opacity="{1-i*.11:.2f}" '
                   f'class="part" style="animation-delay:-{(7-i)*.105:.3f}s"/>'
                   for i in reversed(range(8)))
    return f'<style>{css}</style><g visibility="hidden">{dots}</g>'


def graph(days: dict, dark: bool, animate: bool = True) -> str:
    first = min(days)
    start = first - timedelta(days=(first.weekday()+1) % 7)
    shades = (["#202d3d", "#35548a", "#427cd2", BLUE, CYAN] if dark else
              ["#dce6f1", "#93c8ec", "#4886c7", "#1969b7", "#003f88"])
    peak = max(days.values()) or 1
    cells, points = [], []
    for day, n in days.items():
        week, dow = divmod((day-start).days, 7)
        x, y = 36 + week * 18, 33 + dow * 18
        if day.day == 1 and week < 52:
            cells.append(text(x, 23, day.strftime("%b"), FG if dark else "#334256", 15))
        shade = shades[min(4, (4*n+peak-1)//peak)]
        cells.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{shade}">'
                     f'<title>{day} · {n}</title></rect>\n')
        if n:
            points.append((x+7, y+7))
    body = "".join(cells)
    if animate:
        body += snake(points, "#c7a5ff" if dark else "#6730b8")
    return svg(1024, 176, f"{sum(days.values())} contributions across {len(points)} active days",
               body, BG if dark else "#f6f8fa")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["metrics", "snake", "all"])
    mode = parser.parse_args().mode
    days = read_days(get(f"https://github.com/users/{USER}/contributions"))
    results = {}
    if mode in {"metrics", "all"}:
        stats = repositories()
        results["metrics.svg"] = metrics(days, stats)
        results["metrics-mobile.svg"] = metrics(days, stats, True)
    if mode in {"snake", "all"}:
        for theme in ("dark", "light"):
            results[f"snake-{theme}.svg"] = graph(days, theme == "dark")
            results[f"calendar-{theme}.svg"] = graph(days, theme == "dark", animate=False)
    for source in results.values():
        ET.fromstring(source)
    for filename, source in results.items():
        (ASSETS / filename).write_text(source, encoding="utf-8", newline="\n")
    print(f"Verified calendar through {max(days)}. {sum(days.values())} contributions.")


if __name__ == "__main__":
    main()
