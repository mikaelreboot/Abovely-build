#!/usr/bin/env python3
"""Regenerate the figures in README.md and the SVG charts in charts/.

All numbers are computed from the history of the private source repository
(commit dates and authors) and from its merged pull-request list.
Nothing is hard-coded except the descriptions of the hand-written milestones.

Usage (no third-party packages needed, only git, the GitHub CLI and Python 3.9+):

    ABOVELY_SRC_REPO=/path/to/local/clone \
    ABOVELY_SRC_SLUG=owner/name \
    ABOVELY_FOUNDER_EMAIL=<founder author email> \
    python3 generate.py [--fetch]

Options / environment variables
    --repo   / ABOVELY_SRC_REPO       local clone of the private repository
    --slug   / ABOVELY_SRC_SLUG       owner/name, used only for `gh pr list`
    --founder-email / ABOVELY_FOUNDER_EMAIL  author email of the founder;
                                      every other author counts as an AI agent
    --ref    / ABOVELY_SRC_REF        branch to analyse (default: origin/main)
    --fetch                           run `git fetch origin` first
"""
import argparse
import collections
import datetime as dt
import json
import os
import re
import subprocess
import sys
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Jerusalem")
HERE = os.path.dirname(os.path.abspath(__file__))
WORK_START, WORK_END = 9, 19          # 09:00 to 18:59 counts as "working hours"
NIGHT_START, NIGHT_END = 22, 6        # 22:00 to 05:59 counts as "night"
WEEKEND = {4, 5}                      # Israel: Friday (4) and Saturday (5), Monday=0

C_FOUNDER = "#1f6feb"
C_AGENTS = "#e07b00"
C_TEXT = "#24292f"
C_MUTED = "#57606a"
C_GRID = "#d0d7de"
C_BG = "#ffffff"
HEAT = ["#ebedf0", "#c6dbef", "#6baed6", "#2171b5", "#08306b"]
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

# Hand-written milestones: (ISO date, text). Every date is checked against the
# git history or the merged pull-request list by the person who maintains the
# file; the computed milestones (Nth commit, Nth pull request) are added below.
MILESTONES = [
    ("2026-10-11", "First commit: the first working version of the platform."),
    ("2026-10-12", "The site is available in three languages: English, French and Hebrew (right-to-left)."),
    ("2026-10-14", "First 360° drone panoramas, from a test flight, with a height selector."),
    ("2026-10-15", "Advertiser area and drone-mission management added."),
    ("2026-11-10", "Neighbourhood flyover: navigation along a route of 360° drone panoramas."),
    ("2026-11-17", "Enquiry forms now notify the advertiser concerned."),
    ("2026-11-17", "The agents' shared written knowledge base is maintained through weekly reviews; the first review is merged."),
    ("2026-11-22", "Photo gallery, full-screen map and a year-by-year aerial imagery slider (1997 to 2026)."),
    ("2026-11-23", "360° drone views of individual towers added."),
    ("2026-12-05", "Additional city-data map layers (transport, census, planning, public shelters)."),
    ("2026-12-06", "Bus lines added to the map, showing the lines that serve an address."),
    ("2026-12-13", "A new flyover route in the north of the city: 9 HD 360° drone viewpoints from Sde Dov to Ramat Aviv HaHadasha."),
    ("2026-12-15", "Accessibility improvements: larger touch targets and stronger text contrast."),
    ("2026-12-16", "Planning, permits and construction sites grouped in a single Upcoming buildings map layer."),
    ("2026-12-16", "A buyer's AI agent can query the municipal map layers."),
    ("2026-12-21", "A single shared header across the site, and a light editorial style for the map."),
    ("2026-12-22", "Six more 360° drone viewpoints, linking the Yarkon Park and the Old North to Habima, Rothschild and Carlebach."),
    ("2026-12-22", "Interface polish on desktop and phone: touch behaviour, keyboard focus and reduced motion."),
]


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout


def get_args():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", default=os.environ.get("ABOVELY_SRC_REPO"))
    p.add_argument("--slug", default=os.environ.get("ABOVELY_SRC_SLUG"))
    p.add_argument("--founder-email", default=os.environ.get("ABOVELY_FOUNDER_EMAIL"))
    p.add_argument("--ref", default=os.environ.get("ABOVELY_SRC_REF", "origin/main"))
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--include-hours", action="store_true",
                   help="also publish the hourly profile (commits by hour, outside 09:00-19:00, night) "
                        "and the time-zone mention; OFF by default (founder activity/absence profile)")
    a = p.parse_args()
    for k in ("repo", "slug", "founder_email"):
        if not getattr(a, k):
            sys.exit(f"missing --{k.replace('_', '-')}")
    return a


def load_commits(a):
    if a.fetch:
        run(["git", "fetch", "origin", "-q"], cwd=a.repo)
    out = run(["git", "log", a.ref, "--format=%at|%ae|%P"], cwd=a.repo)
    rows = []
    for line in out.splitlines():
        ts, email, parents = line.split("|", 2)
        t = dt.datetime.fromtimestamp(int(ts), TZ)
        rows.append({
            "t": t,
            "founder": email.strip().lower() == a.founder_email.lower(),
            "merge": len(parents.split()) > 1,
        })
    rows.sort(key=lambda r: r["t"])
    return rows


def load_prs(a):
    out = run(["gh", "pr", "list", "-R", a.slug, "--state", "merged", "--limit", "1000",
               "--json", "mergedAt,mergeCommit"])
    data = json.loads(out)
    times = sorted(dt.datetime.fromisoformat(p["mergedAt"].replace("Z", "+00:00")).astimezone(TZ)
                   for p in data)
    shas = {p["mergeCommit"]["oid"] for p in data if p.get("mergeCommit")}
    # main-line (first-parent) commits that are not the merge of a pull request
    fp = run(["git", "log", a.ref, "--first-parent", "--format=%H|%at"], cwd=a.repo).split()
    direct = [dt.datetime.fromtimestamp(int(x.split("|")[1]), TZ) for x in fp if x.split("|")[0] not in shas]
    return times, direct


# Automated test files: a tracked file at the analysed ref whose name ends in
# "_test.<ext>" (the repository's naming convention for its test files), or in
# ".test.<ext>" / ".spec.<ext>", or starts with "test_" and ends in ".py".
# Helpers, fixtures, seed data, state scripts and runners are not counted,
# because they do not carry the test-file name.
TEST_FILE_RE = re.compile(r"(_test|\.test|\.spec)\.[A-Za-z0-9]+$|^test_[^/]*\.py$")


def count_test_files(a):
    out = subprocess.run(["git", "ls-tree", "-r", "-z", "--name-only", a.ref], cwd=a.repo,
                         check=True, capture_output=True).stdout.decode("utf-8", "surrogateescape")
    names = [p.rsplit("/", 1)[-1] for p in out.split("\0") if p]
    return sum(1 for n in names if TEST_FILE_RE.search(n))


def pct(n, d):
    return f"{100.0 * n / d:.1f}%"


def fmt_date(d):
    return f"{d.day} {d.strftime('%b %Y')}"


def compute(commits, prs, direct, today):
    n = len(commits)
    founder = sum(c["founder"] for c in commits)
    first, last = commits[0]["t"].date(), commits[-1]["t"].date()
    by_day = collections.Counter(c["t"].date() for c in commits)
    by_hour = {True: [0] * 24, False: [0] * 24}
    for c in commits:
        by_hour[c["founder"]][c["t"].hour] += 1
    hours = [by_hour[True][h] + by_hour[False][h] for h in range(24)]
    outside = sum(v for h, v in enumerate(hours) if not (WORK_START <= h < WORK_END))
    night = sum(v for h, v in enumerate(hours) if h >= NIGHT_START or h < NIGHT_END)
    wk_il = sum(1 for c in commits if c["t"].weekday() in WEEKEND)
    wk_sat_sun = sum(1 for c in commits if c["t"].weekday() in (5, 6))
    merges = sum(c["merge"] for c in commits)
    first_pr = prs[0].date() if prs else None
    direct_n = len(direct)
    direct_last = max(direct).date() if direct else None
    nth = lambda lst, k: lst[k - 1] if len(lst) >= k else None
    return {
        "total": n, "founder": founder, "agents": n - founder, "merges": merges,
        "first": first, "last": last, "today": today,
        "calendar_days": (today - first).days + 1,
        "active_days": len(by_day), "by_day": by_day,
        "peak_day": max(by_day.items(), key=lambda kv: kv[1]),
        "outside": outside, "night": night, "hours": hours, "by_hour": by_hour,
        "hours_covered": sum(1 for v in hours if v),
        "weekend_il": wk_il, "weekend_satsun": wk_sat_sun,
        "prs": len(prs), "first_pr": first_pr, "direct_n": direct_n, "direct_last": direct_last,
        "pr_dates": {k: nth(prs, k) for k in (100, 200)},
        "commit_dates": {k: nth(commits, k)["t"] if nth(commits, k) else None for k in (100, 500, 1000)},
    }


# ----------------------------------------------------------------- charts
def svg_open(w, h, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="t d" font-family="{FONT}">\n'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc>\n'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="{C_BG}" stroke="{C_GRID}"/>\n')


def text(x, y, s, size=12, fill=C_MUTED, anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{s}</text>\n')


def legend(x, y):
    return (f'<rect x="{x}" y="{y-10}" width="12" height="12" rx="2" fill="{C_FOUNDER}"/>'
            + text(x + 18, y, "Founder") +
            f'<rect x="{x+90}" y="{y-10}" width="12" height="12" rx="2" fill="{C_AGENTS}"/>'
            + text(x + 108, y, "AI agents"))


def nice_max(v):
    for s in (5, 10, 20, 25, 50, 100, 150, 200, 250, 300, 400, 500, 600, 800, 1000, 1500, 2000):
        if v <= s:
            return s
    return int(v) + 1


def chart_heatmap(s, commits, path, include_hours=False):
    tz = " (Tel Aviv time)" if include_hours else ""
    first = s["first"]
    start = first - dt.timedelta(days=first.weekday())          # Monday of first week
    weeks = ((s["today"] - start).days // 7) + 1
    gap, left, top = 4, 44, 70
    cell = max(10, min(36, int((760 - left - 24) / weeks) - gap))
    w = max(760, left + weeks * (cell + gap) + 24)
    h = top + 7 * (cell + gap) + 78
    vals = sorted(v for v in s["by_day"].values())
    q = lambda f: vals[min(len(vals) - 1, int(f * len(vals)))]
    th = [1, q(0.25), q(0.5), q(0.75)]                           # level thresholds
    th = sorted(set(th))
    while len(th) < 4:
        th.append(th[-1] + 1)

    def level(v):
        if v == 0:
            return 0
        return 1 + sum(1 for t_ in th[1:] if v >= t_)

    o = svg_open(w, h, "Daily activity", "Number of commits per day, from the first commit to today.")
    o += text(left, 26, "Daily activity: all commits, founder and AI agents", 15, C_TEXT, weight="600")
    o += text(left, 44, f"{fmt_date(first)} to {fmt_date(s['today'])}. One square is one day{tz}; darker means more commits.", 11)
    for i, name in ((0, "Mon"), (2, "Wed"), (4, "Fri"), (6, "Sun")):
        o += text(left - 8, top + i * (cell + gap) + cell / 2 + 4, name, 10, anchor="end")
    last_month = None
    for wk in range(weeks):
        monday = start + dt.timedelta(days=7 * wk)
        for d in range(7):
            day = monday + dt.timedelta(days=d)
            if day < first or day > s["today"]:
                continue
            v = s["by_day"].get(day, 0)
            x, y = left + wk * (cell + gap), top + d * (cell + gap)
            o += (f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{HEAT[level(v)]}">'
                  f'<title>{day.isoformat()}: {v} commits</title></rect>\n')
        mid = monday + dt.timedelta(days=3)
        if mid.month != last_month and monday + dt.timedelta(days=6) >= first:
            o += text(left + wk * (cell + gap), top - 8, mid.strftime("%b"), 10)
            last_month = mid.month
    ly = top + 7 * (cell + gap) + 14
    o += text(left, ly + 11, "Fewer", 10)
    for i, col in enumerate(HEAT):
        o += f'<rect x="{left+36+i*18}" y="{ly}" width="14" height="14" rx="2" fill="{col}"/>\n'
    o += text(left + 36 + 5 * 18 + 4, ly + 11, "More", 10)
    labels = ["0", f"1 to {th[1]-1}" if th[1] > 2 else "1", f"{th[1]} to {th[2]-1}", f"{th[2]} to {th[3]-1}", f"{th[3]}+"]
    o += text(left, ly + 36, "Commits per day, from lightest to darkest: " + ", ".join(labels) + ".", 10)
    o += "</svg>\n"
    open(path, "w").write(o)


def chart_weekly(s, commits, path, include_hours=False):
    tz = " (Tel Aviv time)" if include_hours else ""
    start = s["first"] - dt.timedelta(days=s["first"].weekday())
    weeks = ((s["today"] - start).days // 7) + 1
    fo, ag = [0] * weeks, [0] * weeks
    for c in commits:
        i = (c["t"].date() - start).days // 7
        (fo if c["founder"] else ag)[i] += 1
    mx = nice_max(max(f + a for f, a in zip(fo, ag)))
    w, h, left, top, bottom = 760, 380, 56, 74, 58
    pw, ph = w - left - 24, h - top - bottom
    bw = pw / weeks
    o = svg_open(w, h, "Commits per week", "Weekly commits, split between the founder and AI agents.")
    o += text(left, 26, "Commits per week: founder and AI agents", 15, C_TEXT, weight="600")
    o += text(left, 44, f"Weeks start on Monday{tz}. The last bar is the current week so far.", 11)
    o += legend(left, 62)
    for k in range(5):
        v = mx * k / 4
        y = top + ph - ph * k / 4
        o += f'<line x1="{left}" x2="{w-24}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C_GRID}" stroke-width="1"/>\n'
        o += text(left - 8, y + 4, f"{v:.0f}", 10, anchor="end")
    for i in range(weeks):
        x = left + i * bw + bw * 0.12
        bwid = bw * 0.76
        hf, ha = ph * fo[i] / mx, ph * ag[i] / mx
        wk = start + dt.timedelta(days=7 * i)
        o += (f'<rect x="{x:.1f}" y="{top+ph-ha:.1f}" width="{bwid:.1f}" height="{ha:.1f}" fill="{C_AGENTS}">'
              f'<title>Week of {wk.isoformat()}: {ag[i]} AI agents, {fo[i]} founder</title></rect>\n')
        o += (f'<rect x="{x:.1f}" y="{top+ph-ha-hf:.1f}" width="{bwid:.1f}" height="{hf:.1f}" fill="{C_FOUNDER}">'
              f'<title>Week of {wk.isoformat()}: {fo[i]} founder, {ag[i]} AI agents</title></rect>\n')
        if i % 2 == 0:
            o += text(x + bwid / 2, top + ph + 16, wk.strftime("%d %b").lstrip("0"), 9, anchor="middle")
    o += text(left + pw / 2, h - 12, "Week beginning", 10, anchor="middle")
    o += "</svg>\n"
    open(path, "w").write(o)


def chart_hours(s, commits, path):
    fo, ag = s["by_hour"][True], s["by_hour"][False]
    mx = nice_max(max(f + a for f, a in zip(fo, ag)))
    w, h, left, top, bottom = 760, 380, 56, 74, 58
    pw, ph = w - left - 24, h - top - bottom
    bw = pw / 24
    o = svg_open(w, h, "Commits by hour of day", "Commits by hour of the day in Tel Aviv time, founder and AI agents.")
    o += text(left, 26, "Commits by hour of day (Tel Aviv time)", 15, C_TEXT, weight="600")
    o += text(left, 44, f"All {s['total']:,} commits since {fmt_date(s['first'])}. The shaded band is 09:00 to 19:00.", 11)
    o += legend(left, 62)
    bx, bwid = left + WORK_START * bw, (WORK_END - WORK_START) * bw
    o += f'<rect x="{bx:.1f}" y="{top}" width="{bwid:.1f}" height="{ph}" fill="#f6f8fa"/>\n'
    for k in range(5):
        v = mx * k / 4
        y = top + ph - ph * k / 4
        o += f'<line x1="{left}" x2="{w-24}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C_GRID}" stroke-width="1"/>\n'
        o += text(left - 8, y + 4, f"{v:.0f}", 10, anchor="end")
    for hr in range(24):
        x = left + hr * bw + bw * 0.12
        bwid2 = bw * 0.76
        hf, ha = ph * fo[hr] / mx, ph * ag[hr] / mx
        lab = f"{hr:02d}:00 to {hr:02d}:59"
        o += (f'<rect x="{x:.1f}" y="{top+ph-ha:.1f}" width="{bwid2:.1f}" height="{ha:.1f}" fill="{C_AGENTS}">'
              f'<title>{lab}: {ag[hr]} AI agents, {fo[hr]} founder</title></rect>\n')
        o += (f'<rect x="{x:.1f}" y="{top+ph-ha-hf:.1f}" width="{bwid2:.1f}" height="{hf:.1f}" fill="{C_FOUNDER}">'
              f'<title>{lab}: {fo[hr]} founder, {ag[hr]} AI agents</title></rect>\n')
        o += text(x + bwid2 / 2, top + ph + 16, f"{hr:02d}", 10, anchor="middle")
    o += text(left + pw / 2, h - 12, "Hour of day (00 = midnight to 00:59)", 10, anchor="middle")
    o += "</svg>\n"
    open(path, "w").write(o)


# ----------------------------------------------------------------- README
def readme(s, include_hours=False):
    n = s["total"]
    f = lambda v: f"{v:,}"
    pk_day, pk_n = s["peak_day"]
    ms = list(MILESTONES)
    for k, d in s["commit_dates"].items():
        if d:
            ms.append((d.date().isoformat(), f"The {k:,}th commit."))
    for k, d in s["pr_dates"].items():
        if d:
            ms.append((d.date().isoformat(), f"The {k:,}th pull request merged."))
    if s["first_pr"]:
        ms.append((s["first_pr"].isoformat(), "First pull request merged."))
    ms.sort()
    ms_md = "\n".join(f"| {fmt_date(dt.date.fromisoformat(d))} | {t} |" for d, t in ms)
    tz_note = " Times are Tel Aviv time." if include_hours else ""
    hours_rows = time_note = hours_chart = ""
    if include_hours:
        hours_rows = (f"| Commits outside 09:00 to 19:00 | {f(s['outside'])} ({pct(s['outside'], n)}) |\n"
                      f"| Commits at night, 22:00 to 06:00 | {f(s['night'])} ({pct(s['night'], n)}) |\n"
                      f"| Hours of the day with at least one commit | {s['hours_covered']} of 24 |\n")
        time_note = ("- Commit times are the times at which each change was authored, converted to "
                     "Tel Aviv time (including the change of clock in October).\n")
        hours_chart = "\n![Commits by hour of day, Tel Aviv time](charts/commits-by-hour.svg)\n"
    return f"""# Abovely: a build log

[**Abovely**](https://abovely.com) is a real-estate platform for Tel Aviv, in English, French and Hebrew, built around drone views of the city's towers and new developments. It is built by one founder, Mikaël Benfredj, who works with a team of AI agents running on Grok Bot. There are no other developers and no outside agency. The agents work on product, code, design, drone production and operations; the founder sets the direction and takes the decisions.

This repository is a public record of that work. It contains no source code and no product material: only figures and charts computed from the activity history of the private repository. The founder wants the method to be visible, including how much of the work is done by AI agents.

**[→ Changelog: every feature added to Abovely, month by month](CHANGELOG.md)**

## Key figures

Period: {fmt_date(s['first'])} (first commit) to {fmt_date(s['today'])}.{tz_note}

| Measure | Figure |
| --- | --- |
| Commits in total | **{f(n)}** |
| Recorded under the founder's own identity | {f(s['founder'])} ({pct(s['founder'], n)}) |
| Recorded by AI agents | {f(s['agents'])} ({pct(s['agents'], n)}) |
| Pull requests merged | **{f(s['prs'])}** |
| Automated test files in the repository | **{f(s['test_files'])}** |
| Days with at least one commit | **{s['active_days']} of {s['calendar_days']}** calendar days since the first commit |
| Busiest day | {fmt_date(pk_day)}, {f(pk_n)} commits |
{hours_rows}| Commits on Friday or Saturday (the Israeli weekend) | {f(s['weekend_il'])} ({pct(s['weekend_il'], n)}) |
| Commits on Saturday or Sunday | {f(s['weekend_satsun'])} ({pct(s['weekend_satsun'], n)}) |

How to read these figures:

- A commit is one recorded change. Each commit is attributed to the identity that recorded it. Anything not recorded under the founder's identity is counted as the work of an AI agent, which includes an AI coding agent and the agents described below. A commit under the founder's identity is not necessarily typed by hand: the founder also directs agents from his own account.
- The total includes {f(s['merges'])} merge commits, which record the combining of work from different branches.
- Early in the project, before the first pull request on 20 October 2026, {f(s['direct_n'])} changes were committed directly to the main line. Since then, changes reach the main line through pull requests.
- Automated test files: tracked files on the main line whose name ends in `_test.<ext>` (the naming convention used for the repository's test files), or in `.test.<ext>` or `.spec.<ext>`, or that start with `test_` and end in `.py`. Helpers, fixtures, seed data and scripts that only prepare a test environment are not counted. The figure is the number of test files, not the number of individual test cases.
{time_note}
## Activity

![Daily activity heatmap](charts/activity-heatmap.svg)

![Commits per week, founder and AI agents](charts/commits-per-week.svg)
{hours_chart}
## How the team works

**The founder decides; the agents execute.** Product direction, priorities and everything that concerns the company's relations with third parties stay with the founder. The agents carry out the work, each in a defined role, and report to a coordinating agent, so that the founder deals with a single point of contact.

The team is described here by role only:

| Role | What it does |
| --- | --- |
| Coordination (chief of staff) | Receives the founder's instructions, distributes the work among the other agents, follows up, and reports back to him. |
| Development | Writes and tests the code of the platform. |
| Map | Works on the interactive map and the city-data layers. |
| Design and user experience | Designs the interface and reviews interface changes. |
| Security review | Reviews changes that touch authentication, personal data, secrets or new endpoints before they are merged. |
| Hebrew language | Proofreads every Hebrew text. |
| Legal and compliance | Helps prepare legal and compliance questions, including for drone operations; decisions stay with the founder and qualified professionals. |
| Listings intake | Receives and prepares property listings for the platform. |
| Drone missions | Prepares missions and processes the drone material that becomes the 360° views. |

**Method.** Changes are merged through pull requests. Changes touching authentication, personal data, secrets or new endpoints get a dedicated security review before merge; interface changes get a design review. The agents keep a shared written knowledge base, reviewed every week, and each mistake leads to a written rule so that it is not repeated.

## Milestones

| Date | Milestone |
| --- | --- |
{ms_md}

## About

Abovely Israel Ltd, Tel Aviv. [abovely.com](https://abovely.com)

*Figures updated automatically from the private repository history. Generated on {fmt_date(s['today'])}.*
"""


def main():
    a = get_args()
    commits = load_commits(a)
    prs, direct = load_prs(a)
    today = dt.datetime.now(TZ).date()
    s = compute(commits, prs, direct, today)
    s["test_files"] = count_test_files(a)
    os.makedirs(os.path.join(HERE, "charts"), exist_ok=True)
    ih = a.include_hours
    chart_heatmap(s, commits, os.path.join(HERE, "charts", "activity-heatmap.svg"), ih)
    chart_weekly(s, commits, os.path.join(HERE, "charts", "commits-per-week.svg"), ih)
    hours_svg = os.path.join(HERE, "charts", "commits-by-hour.svg")
    if ih:
        chart_hours(s, commits, hours_svg)
    elif os.path.exists(hours_svg):
        os.remove(hours_svg)
    open(os.path.join(HERE, "README.md"), "w").write(readme(s, ih))
    print(json.dumps({k: (str(v) if not isinstance(v, (int, list, dict)) else v)
                      for k, v in s.items() if k not in ("by_day", "by_hour")}, indent=1, default=str))


if __name__ == "__main__":
    main()
