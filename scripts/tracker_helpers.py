"""Render transparent public PR evidence and a filterable static dashboard."""
from collections import Counter
import html
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Editorial taxonomy by upstream project; unclassified projects are not inferred.
DOMAINS = {
    "flaml": "ML / statistics", "cspgen": "Graph algorithms",
    "macro-brief-agent": "ML / statistics", "ml-failure-lab": "ML / statistics",
    "overfit-audit": "ML / statistics", "delivery-time-quantiles": "ML / statistics",
    "mapie": "ML / statistics", "pytorch": "ML / statistics", "datasets": "Data engineering",
    "pygraphistry": "Data engineering", "pulsegrid-data-fabric-v2": "Data engineering",
    "openuhi": "Data analysis", "raspa-skill": "Scientific computing", "sympy": "Scientific computing",
    "agentest": "AI evaluation", "variant-ab-testing": "Experiment tooling",
    "docling-core": "Data engineering", "dblp-explorer": "Data engineering",
    "seniords": "ML / statistics", "tensordict": "ML / statistics",
    "strands-decider": "AI evaluation",
    "libreevolve": "AI evaluation", "ads-ranking-pipeline": "ML / statistics",
    "caladan": "Scientific computing", "shopfloor-insights": "Data analysis",
    "noxforge": "Experiment tooling", "local-writing-studio": "AI evaluation",
    "ai-status-hub": "Developer tooling", "architecture-copilot": "Developer tooling",
    "bindery-cli": "Developer tooling", "distill": "Developer tooling",
    "wirecheck": "Developer tooling", "coverwhy": "Developer tooling",
    "avenis-linkcheck": "Developer tooling", "packready": "Developer tooling",
    "branchweft": "Developer tooling", "terminal-agent": "Developer tooling",
    "creator-skills": "Developer tooling", "rebulk": "Developer tooling", "finflow": "Data engineering",
    "futures-session-toolkit": "Data analysis",
    "numpyro": "ML / statistics", "featlens": "ML / statistics",
    "featrs": "ML / statistics", "noweda": "Data analysis",
    "ai-voice-deepfake-detector": "AI evaluation", "sie": "ML / statistics",
    "chatwith-government": "Data engineering", "unslop": "AI evaluation",
    "snagline": "ML / statistics", "rag-crucible---security-reliability-evaluation-platform-for-rag": "AI evaluation",
    "eureka_trainkit": "ML / statistics", "modo-sim": "Experiment tooling"
}
URL = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/pull/([0-9]+)")

def parts(pr):
    m = URL.fullmatch(pr["url"])
    if not m or m[1].lower() == "bhumika-231206":
        raise ValueError("Expected an external public GitHub PR URL")
    return m[1], m[2], m[3]

def domain(pr):
    return DOMAINS.get(parts(pr)[1].lower(), "Other engineering")

def validated(data):
    seen = set()
    for key in ("merged", "open", "closed"):
        for pr in data[key]:
            parts(pr)
            if pr["url"].lower() in seen:
                raise ValueError("Duplicate PR across statuses")
            seen.add(pr["url"].lower())
            if key == "merged" and not pr.get("merged_at"):
                raise ValueError("Merged PR has no merge timestamp")
            if key != "merged" and pr.get("merged_at"):
                raise ValueError("Unexpected merge timestamp")
    return data

def table_row(pr, status):
    owner, repo, num = parts(pr)
    title = html.escape(pr["title"].replace("\n", " ")).replace("|", r"\|")
    date = (pr.get("merged_at") or pr.get("updated_at") or "")[:10] or "—"
    return f"| [{owner}/{repo} #{num}]({pr['url']}) | {title} | {domain(pr)} | {status} | {date} |"

def render_tracker(data):
    validated(data)
    merged, open_prs, closed = (data[k] for k in ("merged", "open", "closed"))
    repos = len({"/".join(parts(p)[:2]).lower() for p in merged})
    drafts = sum(p["draft"] for p in open_prs)
    active = len(open_prs) - drafts
    date = data["pr_as_of"]
    summary = f"As of {date}, GitHub lists **{len(merged)} merged public external PRs across {repos} upstream repositories**, **{active} open non-draft PRs**, **{drafts} drafts**, and **{len(closed)} closed without merge**."
    p = ROOT / "README.md"
    old = p.read_text(encoding="utf-8")
    pattern = r"<!-- PR-SUMMARY:START -->.*?<!-- PR-SUMMARY:END -->"
    new, n = re.subn(pattern, lambda _: "<!-- PR-SUMMARY:START -->\n"+summary+"\n<!-- PR-SUMMARY:END -->", old, flags=re.S)
    if n != 1:
        raise ValueError("Expected one README summary marker")
    p.write_text(new, encoding="utf-8")
    months = Counter(p["merged_at"][:7] for p in merged)
    lines = ["# Automated open-source tracker", "", f"PR snapshot: **{date}** (public external repositories only).", "", summary,
             "", "## Monthly merged pull requests", "", "| Month (UTC) | Merged PRs |", "| --- | ---: |"]
    lines += [f"| {m} | {n} |" for m,n in sorted(months.items(),reverse=True)]
    lines += ["", "## Latest merged contributions", ""]
    recent = sorted(merged, key=lambda p: (p["merged_at"], p["url"]), reverse=True)[:5]
    for pr in recent:
        owner, repo, num = parts(pr)
        title = html.escape(pr["title"].replace("\n", " "))
        lines.append(f"- [{owner}/{repo} #{num}]({pr['url']}) — {title} ({pr['merged_at'][:10]} UTC)")
    lines += ["", "## Technical domains (editorial classification)", "", "| Domain | Merged PRs |", "| --- | ---: |"]
    lines += [f"| {d} | {n} |" for d,n in sorted(Counter(domain(p) for p in merged).items(), key=lambda pair: (-pair[1], pair[0]))]
    entries = []
    for heading, group, label in [("Merged", merged, "Merged"), ("Open (non-draft)", [p for p in open_prs if not p["draft"]], "Open"), ("Draft", [p for p in open_prs if p["draft"]], "Draft"), ("Closed without merge", closed, "Closed unmerged")]:
        lines += ["", "## "+heading, "", "| Pull request | Change | Domain | Status | Merge / last update (UTC) |", "| --- | --- | --- | --- | --- |"]
        group = sorted(group, key=lambda p: (p.get("merged_at") or p.get("updated_at") or "",p["url"]), reverse=True)
        lines += [table_row(p,label) for p in group]
        entries += [(p,label) for p in group]
    lines += ["", "[Selected case studies](CONTRIBUTIONS.md) · [GitHub profile](README.md)", ""]
    (ROOT/"OPEN_SOURCE_TRACKER.md").write_text("\n".join(lines),encoding="utf-8")
    render_dashboard(entries, months, (len(merged),repos,active,drafts,len(closed)), date)

def render_dashboard(entries, months, counts, date):
    e = html.escape
    metrics = "".join(f'<div class="metric"><strong>{value}</strong><span>{label}</span></div>' for value,label in zip(counts, ("Merged","Upstream repos","Open","Draft","Closed unmerged")))
    rows = []
    for p,status in entries:
        owner,repo,num=parts(p)
        rows.append(f'<article data-status="{e(status)}" data-domain="{e(domain(p))}"><div class="entry"><a href="{e(p["url"])}">{e(owner+"/"+repo+" #"+num)}</a><span class="status">{e(status)}</span></div><h3>{e(p["title"])}</h3><p>{e(domain(p))} · {e((p.get("merged_at") or p.get("updated_at") or "")[:10])}</p></article>')
    options = "".join(f'<option>{e(d)}</option>' for d in sorted({domain(p) for p,_ in entries}))
    monthly = "".join(f'<li><span>{e(m)}</span><strong>{n}</strong></li>' for m,n in sorted(months.items(),reverse=True))
    template = (ROOT/"scripts"/"dashboard_template.html").read_text(encoding="utf-8")
    replacements = {"@@DATE@@": e(date),"@@METRICS@@":metrics,"@@ROWS@@":"".join(rows),"@@DOMAINS@@":options,"@@MONTHS@@":monthly,"@@COUNT@@":str(len(entries))}
    for k,v in replacements.items():
        template=template.replace(k,v)
    (ROOT/"docs"/"contributions.html").write_text(template,encoding="utf-8")

