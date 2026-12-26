"""Render public-only recruitment evidence; no external widget service."""
from collections import Counter
import datetime as dt
import html
import json
from pathlib import Path

from tracker_helpers import domain, parts, validated

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/assets"
TECH = OUT / "technology-data.json"
PROJECTS = {"QueueLess": ("src/", "frontend/src/"),
            "opensource-compass-v2": ("backend/app/", "frontend/src/")}
EXT = {"py": "Python", "ts": "TypeScript", "tsx": "TypeScript",
       "js": "JavaScript", "jsx": "JavaScript", "css": "CSS", "sql": "SQL", "html": "HTML"}


def source_counts(tree, prefixes):
    if tree.get("truncated"):
        raise ValueError("Incomplete repository tree")
    counts = Counter()
    for entry in tree["tree"]:
        path = entry["path"]
        if entry["type"] == "blob" and path.startswith(prefixes):
            language = EXT.get(path.rsplit(".", 1)[-1])
            if language:
                counts[language] += 1
    return dict(sorted(counts.items()))


def refresh_technology(api, date):
    repos = {}
    for repo, prefixes in PROJECTS.items():
        path = f"/repos/bhumika-231206/{repo}/git/trees/main?recursive=1"
        tree = api(path)
        repos[repo] = {"ref": tree["sha"], "counts": source_counts(tree, prefixes)}
    TECH.write_text(json.dumps({"as_of": date, "repos": repos}, indent=2, sort_keys=True)+"\n")


def write_svg(name, title, width, height, body):
    markup = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title, quote=True)}">'
              f'<rect width="{width}" height="{height}" rx="16" fill="#101c2d"/>'
              f'<g font-family="system-ui,Segoe UI,sans-serif">{body}</g></svg>\n')
    (OUT/name).write_text(markup, encoding="utf-8")


def text(x, y, value, size=14, color="#c8d7e6", weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(str(value))}</text>'


def bar_chart(name, title, rows, note):
    body = text(25, 32, title, 20, "#f0f7ff", 700)
    max_count = max((x[1] for x in rows), default=1) or 1
    for i, (label, count) in enumerate(rows):
        y = 62 + i*30
        body += text(25, y+13, label, 13)
        body += f'<rect x="250" y="{y}" width="465" height="15" rx="5" fill="#24354a"/>'
        body += f'<rect x="250" y="{y}" width="{465*count/max_count:.2f}" height="15" rx="5" fill="#78e8d1"/>'
        body += text(735, y+13, count, 13, "#f0f7ff", 700)
    h = 103+30*len(rows)
    body += text(25, h-20, note, 11)
    write_svg(name, title, 800, h, body)


def render_impact(data):
    validated(data)
    merged, opened, closed = (data[k] for k in ("merged", "open", "closed"))
    date = data["pr_as_of"]
    repos = len({"/".join(parts(p)[:2]).lower() for p in merged})
    drafts = sum(p["draft"] for p in opened)
    resolved = len(merged)+len(closed)
    rate = f"{100*len(merged)/resolved:.1f}%" if resolved else "N/A"
    body = text(25, 32, "Open-source impact", 20, "#f0f7ff", 700)
    for i, (value, label) in enumerate([(len(merged),"Merged external PRs"), (repos,"Upstream repos"), (len(opened)-drafts,"Open non-draft"), (rate,"Merge rate of closed PRs")]):
        x = 25+i*190
        body += text(x, 85, value, 33, "#78e8d1", 700)+text(x, 110, label, 12)
    body += text(25, 143, f"Snapshot {date}  •  {drafts} drafts  •  {len(closed)} closed unmerged", 12)
    write_svg("impact.svg", "Open-source impact", 800, 165, body)
    domains = sorted(Counter(domain(p) for p in merged).items(), key=lambda p: (-p[1],p[0]))
    bar_chart("domains.svg", "Merged PRs by technical domain", domains, f"Editorial project taxonomy • {date} • not a proficiency rating")
    tech = json.loads(TECH.read_text(encoding="utf-8"))
    counts = Counter()
    for repo in tech["repos"].values():
        counts.update(repo["counts"])
    bar_chart("technologies.svg", "Public project source-file breakdown", sorted(counts.items(),key=lambda p:(-p[1],p[0])), f"QueueLess + Compass • selected app directories • {tech['as_of']} • file counts, not lines")
    months = Counter(p["merged_at"][:7] for p in merged)
    lines = ["# Open-source activity reports", "", f"Public external PR snapshot: **{date}**. Dates are UTC.",
             "", "Counts use recorded merge dates; past open/draft status is not reconstructed.",
             "", "| Month | Merged PRs | Repositories with a merge |", "| --- | ---: | ---: |"]
    for month, count in sorted(months.items(), reverse=True):
        group=[p for p in merged if p["merged_at"].startswith(month)]
        lines.append(f"| {month} | {count} | {len({'/'.join(parts(p)[:2]).lower() for p in group})} |")
    for month in sorted(months,reverse=True):
        lines += ["",f"## {month} — merged contributions",""]
        for p in sorted((p for p in merged if p["merged_at"].startswith(month)),key=lambda p:(p["merged_at"],p["url"]),reverse=True):
            owner, repo, num=parts(p)
            title=html.escape(p["title"].replace("\n"," ")).replace("|","&#124;")
            lines.append(f"- {p['merged_at'][:10]} · [{owner}/{repo} #{num}]({p['url']}) — {title} · {domain(p)}")
    lines += ["","[Full current tracker](OPEN_SOURCE_TRACKER.md) · [Selected case studies](CONTRIBUTIONS.md)",""]
    (ROOT/"MONTHLY_REPORTS.md").write_text("\n".join(lines),encoding="utf-8")


def render_research():
    # Values from published QueueLess Phase 3D report; display all named comparable baselines.
    rows=[("Historical queue-state",.6266,1.0457),("Workload",.7415,.6950),
          ("Random forest",.4972,.5547),("XGBoost (preselected)",.5089,.5605)]
    body=text(25,32,"QueueLess • Restricted Y15 test MAE (minutes)",20,"#f0f7ff",700)
    body+=text(25,57,"ID",12,"#93bcfa",700)+text(80,57,"OOD",12,"#78e8d1",700)
    for i,(label,id_mae,ood_mae) in enumerate(rows):
        y=75+i*43
        body+=text(25,y+15,label,13)
        for j,(value,color) in enumerate([(id_mae,"#93bcfa"),(ood_mae,"#78e8d1")]):
            yy=y+18*j
            body+=f'<rect x="230" y="{yy}" width="{450*value/1.1:.2f}" height="12" rx="3" fill="{color}"/>'
            body+=text(695,yy+11,f"{value:.4f}",12)
    body+=text(25,270,"Lower is better • synthetic evaluation only • preselected XGBoost was not the lowest MAE",11)
    write_svg("research-mae.svg","QueueLess synthetic ID and OOD MAE",800,290,body)
