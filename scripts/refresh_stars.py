"""Refresh the README selection from the account's public starred repositories."""
import json
import random
import urllib.request
from pathlib import Path

username = "Leiou1939"
repos = []
for page in range(1, 11):
    url = f"https://api.github.com/users/{username}/starred?per_page=100&page={page}"
    request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "star-radar"})
    with urllib.request.urlopen(request, timeout=30) as response:
        batch = json.load(response)
    repos.extend(r for r in batch if not r["private"])
    if len(batch) < 100:
        break

if not repos:
    raise SystemExit("No public starred repositories found.")

selected = random.sample(repos, min(4, len(repos)))
rows = ["| Repository | Language |", "| :--- | :--- |"]
for repo in selected:
    language = (repo.get("language") or "—").replace("|", " ")
    rows.append(f"| [{repo['full_name']}]({repo['html_url']}) | {language} |")

path = Path("README.md")
readme = path.read_text(encoding="utf-8")
start, end = "<!-- stars:start -->", "<!-- stars:end -->"
before, rest = readme.split(start, 1)
_, after = rest.split(end, 1)
path.write_text(before + start + "\n\n" + "\n".join(rows) + "\n\n" + end + after, encoding="utf-8")
