"""Rewrite the AUTO sections of README.md from GitHub search: pull requests and issues opened in
repositories that aren't this user's own. Run by .github/workflows/readme.yml every hour.

    GITHUB_TOKEN=... python -m scripts.update_readme

The footer's timestamp only moves when something else changed, so quiet hours make no commit.
"""
import datetime
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "kr1xh")
README = Path(__file__).resolve().parents[1] / "README.md"

# what each project's work is about; repos not listed fall back to their latest PR titles
NAMES = {
    "root-project/root": "ROOT (CERN)",
    "kubeflow/pipelines": "Kubeflow Pipelines",
    "kubeflow/notebooks": "Kubeflow Notebooks",
    "sktime/skpro": "sktime / skpro",
    "sktime/skbase": "sktime / skbase",
    "shap/shap": "SHAP",
}
FOCUS = {
    "root-project/root": "I/O correctness in TTree and RNTuple, and integer arithmetic in TMath.",
    "kubeflow/pipelines": "Backend reliability: retry budgets for runtime RPCs, replay-safe artifact writes, run cancellation and MLflow sync.",
    "kubeflow/notebooks": "Reconciliation guards in the Workspace controller's state derivation.",
    "sktime/skpro": "Property tests that check every distribution's moments against its own samples.",
    "sktime/skbase": "A tag and config cache that handed out shared mutable values.",
    "shap/shap": "Polars input for dependence plots through narwhals.",
}
# repos kept off the profile on purpose
HIDDEN = {"Mher-DeLight/cpersist", "Rekin226/Agronaut"}


def search(query: str, token: str | None) -> list:
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page, "sort": "created", "order": "desc"})
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                   **({"Authorization": f"Bearer {token}"} if token else {})})
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)["items"]
        items += batch
        if len(batch) < 100 or page == 10:
            return items
        page += 1


def repo_of(item) -> str:
    return item["repository_url"].split("/repos/", 1)[1]


def replace_section(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"<!--{name}:START-->.*?<!--{name}:END-->", re.S)
    if not pattern.search(text):
        raise ValueError(f"README has no {name} markers")
    return pattern.sub(lambda m: f"<!--{name}:START-->\n{body}\n<!--{name}:END-->", text, count=1)


def group(merged: list, opened: list) -> list:
    rows = {}
    for kind, items in (("merged", merged), ("open", opened)):
        for item in items:
            row = rows.setdefault(repo_of(item), {"repo": repo_of(item), "merged": 0, "open": 0, "items": []})
            row[kind] += 1
            row["items"].append(item)
    for row in rows.values():
        done = [i for i in row["items"] if i.get("closed_at")]
        row["latest"] = (max(done, key=lambda i: i["closed_at"]) if done
                         else max(row["items"], key=lambda i: i["created_at"]))
    return sorted(rows.values(), key=lambda r: (-r["merged"], -r["open"], r["repo"].lower()))


def table(rows: list, user: str) -> str:
    lines = ["| Project | PRs | Focus |", "| --- | --- | --- |"]
    for r in rows:
        link = ("https://github.com/search?type=pullrequests&q="
                + urllib.parse.quote(f"author:{user} type:pr repo:{r['repo']}"))
        counts = " · ".join(f"{r[k]} {k}" for k in ("merged", "open") if r[k])
        recent = sorted(r["items"], key=lambda i: i["created_at"], reverse=True)
        focus = FOCUS.get(r["repo"]) or " · ".join(i["title"] for i in recent[:2])
        latest = r["latest"]
        label = "Latest" if latest.get("closed_at") else "Open"
        lines.append(f"| [{NAMES.get(r['repo'], r['repo'])}]({link}) | {counts} | {focus}<br><sub>{label}: "
                     f"<a href=\"{latest['html_url']}\">#{latest['number']}</a> — {latest['title']}</sub> |")
    return "\n".join(lines)


def bullets(items: list, limit: int) -> str:
    return "\n".join(f"- [{repo_of(i)}#{i['number']}]({i['html_url']}) — {i['title']}" for i in items[:limit]) or "- none right now"


def summary(merged: list, issues: list) -> str:
    projects = len({repo_of(i) for i in merged})
    return (f"Correctness work in scientific and ML infrastructure: data I/O and numerics in C++, "
            f"failure handling in ML pipeline backends, and property tests that catch silent errors. "
            f"**{len(merged)} merged upstream PRs** across {projects} projects, plus **{len(issues)} issues filed** upstream.")


def main() -> bool:
    token = os.environ.get("GITHUB_TOKEN")
    def shown(items: list) -> list:
        return [i for i in items if repo_of(i) not in HIDDEN]

    merged = shown(search(f"author:{USER} type:pr is:merged -user:{USER}", token))
    opened = shown(search(f"author:{USER} type:pr is:open -user:{USER}", token))
    issues = shown(search(f"author:{USER} type:issue -user:{USER}", token))
    old = README.read_text(encoding="utf-8")
    new = old
    new = replace_section(new, "SUMMARY", summary(merged, issues))
    new = replace_section(new, "UPSTREAM", table(group(merged, opened), USER))
    new = replace_section(new, "OPENPRS", bullets(opened, 15))
    new = replace_section(new, "ISSUES", bullets(issues, 10))
    footer = re.compile(r"<!--FOOTER:START-->.*?<!--FOOTER:END-->", re.S)
    if footer.sub("", new) == footer.sub("", old):
        print("no change")
        return False
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    new = replace_section(new, "FOOTER", f"<sub>Auto-updated {stamp} · <a href=\".github/workflows/readme.yml\">workflow</a></sub>")
    README.write_text(new, encoding="utf-8")
    print(f"updated: {len(merged)} merged, {len(opened)} open, {len(issues)} issues")
    return True


if __name__ == "__main__":
    main()
