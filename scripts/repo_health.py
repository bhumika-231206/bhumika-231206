"""Read public workflow status and create custom evidence-backed milestones."""
from pathlib import Path
import html
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
OWNER = "bhumika-231206"
PROJECTS = {
    "QueueLess": ("ci.yml", "codeql.yml", "docs-check.yml"),
    "opensource-compass-v2": ("ci.yml", "codeql.yml", "docs-check.yml"),
    "DriftGuard": ("ci.yml", None, None),
    "ml-research-lab": ("research.yml", None, None),
}
LABELS = ("CI / coverage", "CodeQL", "Documentation")
STATES = {"queued", "in_progress", "completed", "waiting", "requested", "pending"}
CONCLUSIONS = {"success", "failure", "cancelled", "skipped", "timed_out", "action_required", "neutral", "stale", "startup_failure"}


def collect(api):
    result = {}
    for repo in PROJECTS:
        rows = []
        for workflow in PROJECTS[repo]:
            if workflow is None:
                rows.append(None)
                continue
            try:
                response = api(f"/repos/{OWNER}/{repo}/actions/workflows/{workflow}/runs?branch=main&per_page=1")
                run = response["workflow_runs"][0]
                status = run["status"]
                conclusion = run.get("conclusion")
                ident = run["id"]
                if status not in STATES or (conclusion is not None and conclusion not in CONCLUSIONS) or type(ident) is not int or ident <= 0:
                    raise ValueError("invalid response")
                rows.append({"id": ident, "status": status, "conclusion": conclusion})
            except (OSError, KeyError, IndexError, TypeError, ValueError):
                rows.append(None)
        result[repo] = rows
    return result


def render_health(runs, date):
    lines = ["# Public repository health", "", f"Workflow snapshot: **{date}**. Latest main-branch runs, not a security or quality guarantee.", "",
             "| Public project | CI / reproducibility | CodeQL | Documentation |", "| --- | --- | --- | --- |"]
    for repo in PROJECTS:
        cells = []
        for workflow, run in zip(PROJECTS[repo], runs[repo], strict=True):
            if workflow is None:
                cells.append("Not tracked")
            elif run is None:
                cells.append("Unavailable")
            else:
                status = run.get("conclusion") or run["status"]
                url = f"https://github.com/{OWNER}/{repo}/actions/runs/{run['id']}"
                cells.append(f"[{status}]({url})")
        lines.append(f"| [{repo}](https://github.com/{OWNER}/{repo}) | {' | '.join(cells)} |")
    lines += ["", "QueueLess and Compass backend job summaries report coverage. DriftGuard and ML Research Lab CI reproduce their documented experiments. Not tracked means this report does not query a separate workflow for that column; Unavailable means a configured workflow could not be read. CodeQL conclusions describe execution, not an absence of vulnerabilities. No private repositories or paid services are queried.", ""]
    (ROOT/"REPOSITORY_HEALTH.md").write_text("\n".join(lines), encoding="utf-8")


def render_milestones(data):
    merged = len(data["merged"])
    repos = len({p["url"].split("/pull/")[0].lower() for p in data["merged"]})
    days = sum(n > 0 for n in data["days"].values())
    items = [(merged,"Merged external PRs"),(repos,"Upstream repos"),(days,"Active calendar days")]
    body = '<rect width="800" height="152" rx="15" fill="#101c2d"/><g font-family="system-ui, sans-serif">'
    body += '<text x="25" y="31" fill="#f0f7ff" font-size="20" font-weight="700">Verified contribution milestones</text>'
    for i,(value,label) in enumerate(items):
        x=25+258*i
        body += f'<rect x="{x}" y="48" width="238" height="68" rx="10" fill="#24354a"/>'
        body += f'<text x="{x+13}" y="81" fill="#78e8d1" font-size="28" font-weight="700">{value}</text>'
        body += f'<text x="{x+13}" y="103" fill="#c8d7e6" font-size="12">{html.escape(label)}</text>'
    body += f'<text x="25" y="139" fill="#c8d7e6" font-size="11">PRs: {html.escape(data["pr_as_of"])} • calendar: {html.escape(data["as_of"])} • custom evidence cards, not official GitHub trophies</text></g>'
    (ROOT/"docs/assets/milestones.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="152" viewBox="0 0 800 152" role="img" aria-label="Verified contribution milestones">'+body+'</svg>\n',encoding="utf-8")
