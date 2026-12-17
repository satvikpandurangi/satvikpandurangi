"""Render the public profile's contribution graphics from GitHub data."""

import json
import os
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from math import ceil, sqrt
from pathlib import Path
from urllib.request import Request, urlopen


ONE_DAY = timedelta(days=1)
ASSETS = Path(__file__).resolve().parents[1] / "assets"
MINT = "#93f0cc"
COPPER = "#f6bf91"
DATA_COLORS = ("#80dfba", "#eab180", "#9da9f0", "#67b9d4", "#a9bfd0", "#8897ad")

CALENDAR_QUERY = """
query Calendar($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""
REPOS_QUERY = """
query PublicLanguages($login: String!, $cursor: String) {
  user(login: $login) {
    repositories(first: 100, after: $cursor, privacy: PUBLIC, isFork: false, ownerAffiliations: [OWNER]) {
      totalCount
      nodes { primaryLanguage { name } }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def github(token, query, variables):
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "satvik-profile-activity",
        },
    )
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        messages = "; ".join(error["message"] for error in payload.get("errors", []))
        raise RuntimeError(messages or "GitHub did not return the profile data")
    return payload["data"]["user"]


def fetch_activity(token, login, now):
    last = now.date()
    first = last - timedelta(days=364)
    user = github(token, CALENDAR_QUERY, {
        "login": login,
        "from": f"{first.isoformat()}T00:00:00Z",
        "to": now.isoformat(),
    })
    calendar = user["contributionsCollection"]["contributionCalendar"]
    counts = {
        date.fromisoformat(day["date"]): day["contributionCount"]
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    }
    if not counts or min(counts) > first or max(counts) < last - ONE_DAY:
        raise RuntimeError("GitHub returned an incomplete contribution calendar")
    days = [first + timedelta(days=offset) for offset in range(365)]
    daily = [(day, counts.get(day, 0)) for day in days]

    languages = Counter()
    cursor = None
    while True:
        repos = github(token, REPOS_QUERY, {"login": login, "cursor": cursor})["repositories"]
        languages.update(repo["primaryLanguage"]["name"] for repo in repos["nodes"] if repo["primaryLanguage"])
        if not repos["pageInfo"]["hasNextPage"]:
            return daily, repos["totalCount"], languages
        cursor = repos["pageInfo"]["endCursor"]


def calendar_weeks(daily):
    first, last = daily[0][0], daily[-1][0]
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    counts = dict(daily)
    return [
        [(day, counts.get(day)) for day in (sunday + timedelta(days=start + i) for i in range(7))]
        for start in range(0, (last - sunday).days + 1, 7)
    ]


def summarize(daily):
    total = active = streak = longest = 0
    for _, count in daily:
        total += count
        active += count > 0
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    return total, active, longest


def text(x, y, label, kind="small", fill=None):
    color = f' fill="{fill}"' if fill else ""
    return f'<text x="{x}" y="{y}" class="{kind}"{color}>{escape(str(label))}</text>'


def rect(x, y, width, height, fill, radius=0, stroke="none"):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}"'
        f' fill="{fill}" stroke="{stroke}"/>'
    )


def poly(points, fill):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}"/>'


def svg(height, title, description, content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{height}" viewBox="0 0 1080 {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>
<defs>
  <linearGradient id="panel" x2="1" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="#0d1724"/><stop offset="1" stop-color="#152c32"/>
  </linearGradient>
  <linearGradient id="area" x2="0" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="#69d6ad" stop-opacity=".31"/><stop offset="1" stop-color="#69d6ad" stop-opacity="0"/>
  </linearGradient>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="#537185" stroke-opacity=".13"/>
  </pattern>
</defs>
<style>
  text {{font-family:ui-monospace,Consolas,monospace}}
  .title {{font-size:29px;font-weight:700;letter-spacing:-.6px;fill:#edf6ff}}
  .section {{font-size:17px;font-weight:700;fill:#e2edf4}}
  .value {{font-size:27px;font-weight:700}}
  .small {{font-size:15px;fill:#b2c8d5}}
  .axis {{font-size:13px;fill:#b2c8d5}}
  .label {{font-size:12px;letter-spacing:1px;fill:#b2c8d5}}
</style>
{rect(1, 1, 1078, height-2, "url(#panel)", 22, "#527a80")}
{rect(13, 13, 1054, height-26, "url(#grid)", 14)}
{"".join(content)}
</svg>
"""


def metric(x, y, width, label, number, accent):
    return (
        rect(x, y, width, 76, "#101e2d", 10, "#355062")
        + text(x + 14, y + 25, label, "label")
        + text(x + 14, y + 57, f"{number:,}", "value", accent)
    )


def contribution_board(weeks):
    dates = [item for week in weeks for item in week if item[1] is not None]
    total, active, longest = summarize(dates)
    peak = max(count for _, count in dates) or 1
    content = [
        text(35, 50, "3D contribution board", "title"),
        text(37, 79, f"{dates[0][0]:%d %b %Y}  →  {dates[-1][0]:%d %b %Y}"),
        metric(574, 25, 146, "CONTRIBUTIONS", total, MINT),
        metric(731, 25, 146, "ACTIVE DAYS", active, "#b7c4ff"),
        metric(888, 25, 158, "LONGEST STREAK", longest, COPPER),
        text(37, 355, "Each block is one day. Height uses a square-root scale.", "axis"),
        text(846, 355, "SOURCE / GITHUB GRAPHQL", "label"),
    ]
    tiles = []
    for week_index, week in enumerate(weeks):
        for day_index, (day, count) in enumerate(week):
            if count is None:
                continue
            x = 217 + week_index * 22 - day_index * 15
            y = 214 + week_index + day_index * 15
            tiles.append((y, x, day, count))
    for y, x, day, count in sorted(tiles):
        height = 0 if not count else 8 + 103 * sqrt(count / peak)
        top = y - height
        top_points = [(x, top - 7), (x + 10, top), (x, top + 7), (x - 10, top)]
        ratio = sqrt(count / peak)
        colors = (
            ("#27394b", "#27394b", "#26394c") if not count else
            ("#f6bc89", "#a85b40", "#c98153") if ratio >= .79 else
            ("#a1ecce", "#286b62", "#459780") if ratio >= .45 else
            ("#62b8a6", "#23555c", "#307d79")
        )
        first, left, right = colors
        content.append(f'<g><title>{day.isoformat()} · {count} contributions</title>')
        if count:
            content.append(poly([(x-10, top), (x, top+7), (x, y+7), (x-10, y)], left))
            content.append(poly([(x, top+7), (x+10, top), (x+10, y), (x, y+7)], right))
        content.append(poly(top_points, first))
        content.append("</g>")
    return svg(
        377, "3D contribution board",
        f"Isometric calendar for {len(weeks)} weeks. {total} contributions, {active} active days, longest streak {longest} days.",
        content,
    )


def development_telemetry(daily, weeks, repo_count, languages):
    total, active, longest = summarize(daily)
    weekly = [sum(count or 0 for _, count in week) for week in weeks]
    max_week = max(weekly) if weekly else 0
    scale = max(10, ceil(max_week / 10) * 10)
    samples = [
        (75 + index * 638 / max(1, len(weekly) - 1), 325 - count * 95 / scale)
        for index, count in enumerate(weekly)
    ]
    baseline = [(x, 325) for x, _ in (samples[-1], samples[0])]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in samples)
    content = [
        text(34, 48, "Development telemetry", "title"),
        text(36, 74, f"365-day snapshot  /  through {daily[-1][0]:%d %b %Y}"),
        metric(32, 94, 245, "CONTRIBUTIONS", total, MINT),
        metric(289, 94, 245, "ACTIVE DAYS", active, "#b7c4ff"),
        metric(546, 94, 245, "LONGEST STREAK", longest, COPPER),
        metric(803, 94, 245, "PUBLIC ORIGINAL REPOS", repo_count, "#a6d9f2"),
        rect(32, 186, 706, 191, "#101c2b", 12, "#355062"),
        rect(750, 186, 298, 191, "#101c2b", 12, "#355062"),
        text(48, 211, "Weekly contribution signal", "section"),
        text(765, 211, "Public repository languages", "section"),
        text(765, 231, "Primary language by repository count", "axis"),
        text(52, 355, f"{weeks[0][0][0]:%d %b %Y}  →  {daily[-1][0]:%d %b %Y}", "axis"),
        text(555, 355, f"Peak week  /  {max_week:,}", "axis"),
    ]
    for value in (0, scale // 2, scale):
        y = 325 - value * 95 / scale
        content.append(f'<path d="M75 {y:.1f}H714" stroke="#345061" stroke-dasharray="3 5" fill="none"/>')
        content.append(f'<text x="68" y="{y + 4:.1f}" text-anchor="end" class="axis">{value:,}</text>')
    content.extend([
        poly([*samples, *baseline], "url(#area)"),
        f'<polyline points="{points}" fill="none" stroke="{MINT}" stroke-width="2.2" stroke-linejoin="round"/>',
    ])
    if max_week:
        x, y = samples[weekly.index(max_week)]
        content.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.7" fill="{COPPER}" stroke="#2d2733"/>')
    ranked = languages.most_common(5)
    remaining = languages.total() - sum(count for _, count in ranked)
    if remaining:
        ranked.append(("Other", remaining))
    for index, (name, count) in enumerate(ranked):
        y = 248 + index * 20
        content.append(rect(765, y-6, 8, 8, DATA_COLORS[index], 2))
        content.append(text(781, y+2, name, "axis"))
        content.append(rect(905, y-6, 98, 7, "#29394a", 3))
        content.append(rect(905, y-6, round(98 * count / languages.total(), 1), 7, DATA_COLORS[index], 3))
        content.append(text(1017, y+2, count, "axis"))
    if not ranked:
        content.append(text(765, 260, "No public repositories with a language.", "axis"))
    return svg(
        394, "Development telemetry",
        f"365 days: {total} contributions, {active} active days, longest streak {longest}, and {repo_count} public original repositories.",
        content,
    )


def main():
    activity, repo_count, languages = fetch_activity(
        os.environ["GITHUB_TOKEN"], os.environ["PROFILE_LOGIN"], datetime.now(timezone.utc),
    )
    weeks = calendar_weeks(activity)
    (ASSETS / "contribution-board.svg").write_text(contribution_board(weeks[-36:]), encoding="utf-8")
    (ASSETS / "development-telemetry.svg").write_text(
        development_telemetry(activity, weeks[-52:], repo_count, languages), encoding="utf-8",
    )


if __name__ == "__main__":
    main()
