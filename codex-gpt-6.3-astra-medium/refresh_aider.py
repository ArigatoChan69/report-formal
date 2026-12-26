import yaml, csv, requests

u = "https://raw.githubusercontent.com/Aider-AI/aider/main/aider/website/_data/polyglot_leaderboard.yml"
fields = "model date commit_hash edit_format test_cases pass_num_1 pass_num_2 pass_rate_1 pass_rate_2 seconds_per_case total_cost".split()
rows = [
    r
    for r in yaml.safe_load(requests.get(u, timeout=30).content)
    if r.get("commit_hash") in ("32faf82", "cbb5376")
]
assert len(rows) == 5
with open("data/raw/aider.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(fields)
    w.writerows([[r[k] for k in fields] for r in rows])
