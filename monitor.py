"""Build a Turkish Actions summary using only public GitHub metadata."""
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen

AUTHORS = ("emrecoskunz", "Aegvanta")
PROJECTS = ("Microsoft365-PowerShell-Reports", "aegvanta-scopeguard",
            "aegvanta-defensive-ai-benchmark")
UPSTREAM = ("MISP/PyMISP", "PaloAltoNetworks/pan-os-python",
            "nornir-automation/nornir-utils", "napalm-automation/napalm",
            "SigmaHQ/sigma", "mitre-attack/mitreattack-python")
NOW = datetime.now(timezone(timedelta(hours=3)))
DAILY = os.getenv("DAILY") == "true"
STATE = Path(".report/state.json")
SUMMARY = Path(os.environ["GITHUB_STEP_SUMMARY"])
SLUG = re.compile(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+")


def search(alias, terms, fields, limit):
    query = json.dumps("is:public " + terms)
    return (f"{alias}: search(query: {query}, type: ISSUE, first: {limit}) "
            "{ issueCount nodes { " + fields + " } }")


def query():
    fields = """
      ... on PullRequest {
        number state updatedAt reviewDecision
        repository { nameWithOwner isPrivate }
        comments(last: 1) { totalCount nodes { author { login } updatedAt } }
        reviews(last: 1) { totalCount nodes { author { login } state submittedAt } }
        commits(last: 1) { nodes { commit { statusCheckRollup { state } } } }
      }"""
    issue = "... on Issue { number updatedAt repository { nameWithOwner isPrivate } }"
    since = (NOW - timedelta(days=7)).date().isoformat()
    sections = []
    for i, author in enumerate(AUTHORS):
        terms = f"is:pr author:{author} "
        sections.append(search(f"active{i}", terms + "is:open sort:updated-desc", fields, 25))
        sections.append(search(f"closed{i}", terms + f"is:closed updated:>={since} sort:updated-desc", fields, 15))
    for i, name in enumerate(PROJECTS):
        sections.append(f'project{i}: repository(owner: "emrecoskunz", name: "{name}")'
                        ' { isPrivate stargazerCount forkCount issues(states: [OPEN]) { totalCount }'
                        ' pullRequests(states: [OPEN]) { totalCount } }')
    sections.append('pymisp: repository(owner: "MISP", name: "PyMISP") { isPrivate '
                    'latestRelease { tagName publishedAt } '
                    'a: pullRequest(number: 1526) { state } b: pullRequest(number: 1527) { state } }')
    upstream = " ".join("repo:" + name for name in UPSTREAM)
    sections.append(search("help", 'is:issue is:open no:assignee label:"help wanted" '
                           + upstream + " sort:updated-desc", issue, 6))
    own = " ".join("repo:emrecoskunz/" + name for name in PROJECTS)
    sections.append(search("reports", "is:issue is:open " + own + " sort:updated-desc", issue, 10))
    return "query {\n" + "\n".join(sections) + "\n}"


def collect():
    req = Request("https://api.github.com/graphql",
                  data=json.dumps({"query": query()}).encode(),
                  headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                           "Content-Type": "application/json", "User-Agent": "oss-automation"})
    with urlopen(req, timeout=45) as response:
        payload = json.load(response)
    data = payload.get("data")
    if not data or payload.get("errors"):
        errors = {e.get("type", "GraphQL") for e in payload.get("errors", [])}
        paths = [str(e.get("path", ["query"]))[:100] for e in payload.get("errors", [])[:5]]
        raise RuntimeError(f"Incomplete response: {errors} at {paths}. Prior snapshot retained.")
    return data


def link(item, kind):
    repo = item["repository"]
    slug = repo["nameWithOwner"]
    if repo["isPrivate"] or not SLUG.fullmatch(slug):
        raise ValueError("Expected a public GitHub repository")
    number = int(item["number"])
    return f"[{slug}#{number}](https://github.com/{slug}/{kind}/{number})"


def feedback(connection):
    if not connection["nodes"]:
        return "—"
    latest = connection["nodes"][-1]
    login = (latest.get("author") or {}).get("login", "")
    source = "hesap sahibi" if login.lower() in OWNERS else "diğer"
    if not login:
        source = "bilinmiyor"
    return f"{connection['totalCount']} ({source})"


OWNERS = {name.lower() for name in AUTHORS}


def daily_status(now, last_day, requested):
    """Recover the first missed local report on any successful run after 10."""
    today = now.date().isoformat()
    due = now.hour >= 10 and last_day != today
    return requested or due, today if due else last_day


def report(data):
    old = json.loads(STATE.read_text()) if STATE.is_file() else {}
    previous_day = old.pop("_daily_trt", None)
    daily, saved_day = daily_status(NOW, previous_day, DAILY)
    current = {}
    lines = ["# " + ("Günlük katkı raporu" if daily else "Açık kaynak takibi"),
             NOW.strftime("%d.%m.%Y %H:%M TRT"), ""]
    tables = []
    truncated = False
    count = 0
    for group in ("active", "closed"):
        for i in range(len(AUTHORS)):
            result = data[group + str(i)]
            truncated |= result["issueCount"] > len(result["nodes"])
            for pr in result["nodes"]:
                if not pr or pr["repository"]["nameWithOwner"].split("/")[0].lower() in OWNERS:
                    continue
                url = link(pr, "pull")
                if url in current:
                    continue
                count += int(pr["state"] == "OPEN")
                commits = pr["commits"]["nodes"]
                ci = commits[-1]["commit"]["statusCheckRollup"] if commits else None
                row = [url, pr["state"], pr["reviewDecision"] or "—",
                       ci["state"] if ci else "—", feedback(pr["reviews"]), feedback(pr["comments"])]
                current[url] = pr
                tables.append((url, row))
    lines += [f"**Açık harici PR: {count}**" + (" (liste sınırlı)" if truncated else ""),
              "", "Açık PR’ler ve son 7 günde güncellenen kapalı PR’ler. Son iki sütun toplam sayıyı ve son kaydın kaynağını gösterir.",
              "", "| Katkı | Durum | İnceleme | CI | İncelemeler | Yorumlar |",
              "|---|---|---|---|---|---|"]
    for url, row in tables:
        lines.append("| " + " | ".join(row) + " |")

    py = data["pymisp"]
    if py["isPrivate"]:
        raise ValueError("Expected public PyMISP metadata")
    current["PyMISP"] = py
    release = py["latestRelease"] or {}
    tag = re.sub(r"[^a-zA-Z0-9._+-]", "", release.get("tagName", ""))[:48]
    lines += ["", "## PyMISP", "",
              f"[#1526](https://github.com/MISP/PyMISP/pull/1526) {py['a']['state']} · "
              f"[#1527](https://github.com/MISP/PyMISP/pull/1527) {py['b']['state']}",
              "", f"[Son GitHub sürümü](https://github.com/MISP/PyMISP/releases/latest) {tag or '—'}. "
              "Paketin bu değişiklikleri içerdiği ayrıca doğrulanmalıdır.",
              "", "## Projeler", "", "| Depo | Yıldız | Fork | Açık sorun | Açık PR |", "|---|---|---|---|---|"]
    for i, name in enumerate(PROJECTS):
        repo = data[f"project{i}"]
        if repo["isPrivate"]:
            raise ValueError("Expected public project")
        current[name] = repo
        lines.append(f"| [{name}](https://github.com/emrecoskunz/{name}) | {repo['stargazerCount']} "
                     f"| {repo['forkCount']} | {repo['issues']['totalCount']} | {repo['pullRequests']['totalCount']} |")
    lines += ["", "Bu sayılar bağımsız kullanımı kanıtlamaz."]
    for key, title in (("reports", "Projelerdeki açık sorunlar"), ("help", "Atanmamış katkı adayları")):
        result = data[key]
        links = {link(item, "issues"): item["updatedAt"] for item in result["nodes"] if item}
        current.update(links)
        lines += ["", f"## {title} ({result['issueCount']})", ""]
        lines.extend("- " + url for url in links)
    changes = [k for k, v in current.items() if old.get(k) != v]
    if not old:
        highlight = "İlk karşılaştırma kaydı oluşturuldu."
    elif changes:
        highlight = "Yeni veya değişen kayıtlar — " + ", ".join(changes)
    else:
        highlight = "İzlenen kayıtlarda yeni güncelleme yok."
    removed = len(old.keys() - current.keys())
    if removed:
        highlight += f" Önceki listeden çıkan kayıt sayısı {removed}."
    lines[3:3] = [highlight, ""]
    if daily and not DAILY:
        lines[3:3] = ["Günlük rapor, 10.00 TRT sonrasındaki ilk başarılı çalışmada tamamlandı.", ""]
    SUMMARY.write_text("\n".join(lines) + "\n")
    print(f"Public external PRs open: {count}. Current entries: {len(current)}.")
    print(f"Daily report: {daily}. Last daily date (TRT): {saved_day}.")
    if old != current or previous_day != saved_day:
        if saved_day is not None:
            current["_daily_trt"] = saved_day
        STATE.parent.mkdir(exist_ok=True)
        STATE.write_text(json.dumps(current, sort_keys=True))
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            print("changed=true", file=out)


if __name__ == "__main__":
    report(collect())
