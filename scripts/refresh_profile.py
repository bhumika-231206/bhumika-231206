"""Refresh public contribution evidence; no dependencies beyond the standard library."""
import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets"
LOGIN = "bhumika-231206"
DATA = OUT / "profile-data.json"
PALETTE = ["#24354a", "#23585a", "#248681", "#36b6a4", "#79e8cf"]


def api(path, payload=None):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required for live refresh")
    req = urllib.request.Request(
        "https://api.github.com" + path,
        data=json.dumps(payload).encode() if payload else None,
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "User-Agent": "public-profile-refresh", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.load(response)


def prs(status):
    items = []
    for page in range(1, 11):
        q = urllib.parse.urlencode({"q": f"is:pr is:public author:{LOGIN} is:{status}",
                                    "per_page": 100, "page": page, "sort": "updated"})
        result = api("/search/issues?" + q)
        if result.get("incomplete_results") or result["total_count"] > 1000:
            raise RuntimeError("Incomplete GitHub search; retaining previous snapshot")
        for item in result["items"]:
            url = item["html_url"]
            if url.split("/")[3].lower() == LOGIN.lower():
                continue
            items.append({"url": url, "title": item["title"],
                          "draft": item.get("draft", False),
                          "merged_at": item["pull_request"].get("merged_at")})
        if len(result["items"]) < 100:
            break
    return items


def refresh():
    query = """query($login:String!){user(login:$login){contributionsCollection{
    contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    result = api("/graphql", {"query": query, "variables": {"login": LOGIN}})
    if result.get("errors"):
        raise RuntimeError("GitHub calendar query failed; retaining previous snapshot")
    weeks = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = {day["date"]: day["contributionCount"] for week in weeks for day in week["contributionDays"]}
    if not days:
        raise RuntimeError("Empty contribution calendar")
    profile = api("/users/" + LOGIN)
    return {"as_of": max(days), "days": days, "public_repos": profile["public_repos"],
            "merged": prs("merged"), "open": prs("open")}


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label, quote=True)}">'
            f'<rect width="{w}" height="{h}" rx="15" fill="#101c2d"/>'
            f'<g font-family="system-ui,Segoe UI,sans-serif">{body}</g></svg>\n')


def text(x,y,value,size=14,color="#c8d7e6",weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(str(value))}</text>'


def streak(days,end):
    counts = [days.get((end-dt.timedelta(days=i)).isoformat(),0) for i in range(365)][::-1]
    longest=run=0
    for count in counts:
        run = run+1 if count else 0
        longest=max(run,longest)
    return run,longest


def render(data):
    end=dt.date.fromisoformat(data["as_of"])
    days=data["days"]
    total=sum(days.values())
    merged=data["merged"]
    repos=len({p["url"].split("/pull/")[0] for p in merged})
    current,best=streak(days,end)
    date = "Snapshot: " + data["as_of"] + " • GitHub"
    body=text(25,31,"GitHub in numbers",20,"#f0f7ff",700)
    for i,(value,label) in enumerate([(total,"Contributions"),(len(merged),"Merged external PRs"),(repos,"Upstream repos"),(data["public_repos"],"Public repositories")]):
        x=25+190*i
        body+=text(x,81,value,33,"#78e8d1",700)+text(x,105,label,13)
    body+=text(25,136,date,11)
    (OUT/"stats.svg").write_text(svg(800,153,body,"GitHub statistics"),encoding="utf-8")
    body=text(25,31,"Contribution streak",20,"#f0f7ff",700)
    for x,val,label in [(25,current,"Streak ending on snapshot date"),(435,best,"Longest streak in calendar")]:
        body+=text(x,81,str(val)+" days",31,"#78e8d1",700)+text(x,105,label,13)
    body+=text(25,136,date,11)
    (OUT/"streak.svg").write_text(svg(800,153,body,"Contribution streak"),encoding="utf-8")
    vals=[days.get((end-dt.timedelta(days=i)).isoformat(),0) for i in range(59,-1,-1)]
    max_v=max(1,max(vals))
    points=" ".join(f"{26+i*12.65:.1f},{144-v/max_v*91:.1f}" for i,v in enumerate(vals))
    body=text(25,31,"Activity • last 60 days",20,"#f0f7ff",700)
    for y in [53,98,144]:
        body+=f'<path d="M26 {y} H774" stroke="#2b4157" stroke-width="1"/>'
    body+=f'<polygon points="26,144 {points} 772.35,144" fill="#36b6a4" opacity=".13"/><polyline points="{points}" fill="none" stroke="#78e8d1" stroke-width="2.5" stroke-linejoin="round"/>'
    body+=text(25,166,(end-dt.timedelta(days=59)).isoformat(),11)+text(680,166,end.isoformat(),11)
    body+=text(25,190,"Daily contributions • peak "+str(max(vals)),12)
    (OUT/"activity.svg").write_text(svg(800,208,body,"Daily contribution activity"),encoding="utf-8")
    first=end-dt.timedelta(days=364)
    first-=dt.timedelta(days=(first.weekday()+1)%7)
    body=text(25,29,"Contribution snake",20,"#f0f7ff",700)
    cells=[]
    for col in range(53):
        for row in range(7):
            d=first+dt.timedelta(days=col*7+row)
            if d>end: continue
            n=days.get(d.isoformat(),0)
            rank=0 if n==0 else min(4,1+(n-1)//4)
            x,y=25+col*14.2,45+row*14.2
            cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="11" height="11" rx="2" fill="{PALETTE[rank]}"><title>{d}: {n}</title></rect>')
    path=[]
    for row in range(7):
        y=50.5+row*14.2
        for col in (range(53) if row%2==0 else range(52,-1,-1)):
            path.append(f"{30.5+col*14.2:.1f},{y:.1f}")
    d="M"+" L".join(path)
    body+="".join(cells)
    body+=f'<path d="{d}" fill="none" stroke="#ffcf7d" stroke-width="5" stroke-linecap="round" pathLength="100" stroke-dasharray="1.8 98.2" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" from="0" to="-100" dur="24s" repeatCount="indefinite"/></path>'
    body+=f'<circle r="5" fill="#ffd896"><animateMotion dur="24s" repeatCount="indefinite" path="{d}"/></circle>'
    body+=text(25,164,"Actual contribution calendar • "+data["as_of"],11)
    (OUT/"snake.svg").write_text(svg(800,181,body,"Animated snake traverses the contribution calendar"),encoding="utf-8")
    lines=["# Automated open-source tracker","",f"GitHub snapshot: **{data['as_of']}**. Public external PRs only; excludes my own repositories.","",
           f"- **{len(merged)}** merged external PRs across **{repos}** upstream repositories",
           f"- **{len(data['open'])}** open external PRs (drafts included)", "",
           "## Merged","", "| Pull request | Change |", "| --- | --- |"]
    def entry(p):
        url=p["url"]
        name=url.split("github.com/")[1].replace("/pull/"," #")
        title=p["title"].replace("|",r"\|").replace("\n"," ").replace("<","&lt;").replace(">","&gt;")
        return f"| [{name}]({url}) | {title} |"
    lines.extend(entry(p) for p in sorted(merged,key=lambda p:p.get("merged_at") or "",reverse=True))
    lines.extend(["","## Open (not merged)","","| Pull request | Change | Status |","| --- | --- | --- |"])
    lines.extend(entry(p)+(" Draft |" if p.get("draft") else " Open |") for p in data["open"])
    lines.extend(["","[Curated contribution case studies](CONTRIBUTIONS.md) · [GitHub profile](README.md)",""])
    (ROOT/"OPEN_SOURCE_TRACKER.md").write_text("\n".join(lines),encoding="utf-8")


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--snapshot",action="store_true",help="Render existing verified snapshot offline")
    args=parser.parse_args()
    data=json.loads(DATA.read_text(encoding="utf-8")) if args.snapshot else refresh()
    render(data)
    if not args.snapshot:
        DATA.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n",encoding="utf-8")
