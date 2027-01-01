import json, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

username = "SanaMoradi"
headers = {"Accept": "application/vnd.github+json", "User-Agent": "SanaMoradi-profile-metrics"}
token = os.getenv("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"Bearer {token}"

def get_json(url):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

user = get_json(f"https://api.github.com/users/{username}")
repos = get_json(f"https://api.github.com/users/{username}/repos?per_page=100")
owned = [r for r in repos if not r.get("fork", False)]
metrics = [
    ("PUBLIC REPOS", str(user.get("public_repos", 0))),
    ("FOLLOWERS", str(user.get("followers", 0))),
    ("STARS", str(sum(r.get("stargazers_count", 0) for r in owned))),
    ("FORKS", str(sum(r.get("forks_count", 0) for r in owned))),
]
groups = []
for i, (label, value) in enumerate(metrics):
    x = 25 + i * 270
    groups.append(
        f'<g><rect x="{x}" y="20" width="245" height="105" rx="14" fill="#100817" stroke="#b92b9d" stroke-width="1.5"/>'
        f'<text x="{x+122}" y="60" text-anchor="middle" fill="#f7d9f2" font-family="Arial" font-size="14" letter-spacing="2">{label}</text>'
        f'<text x="{x+122}" y="103" text-anchor="middle" fill="#ff4fd8" font-family="Arial" font-size="34" font-weight="bold">{value}</text></g>'
    )
updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="155" viewBox="0 0 1100 155">'
    '<rect width="1100" height="155" rx="18" fill="#08050d"/>'
    + "".join(groups)
    + f'<text x="1075" y="148" text-anchor="end" fill="#b99ab5" font-family="Arial" font-size="10">Updated {updated} UTC</text></svg>'
)
Path("assets/live-metrics.svg").write_text(svg, encoding="utf-8")
print("Updated public GitHub metrics.")
