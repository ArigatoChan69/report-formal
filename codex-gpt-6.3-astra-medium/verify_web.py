"""Optional refresh audit. Never overwrite the curated snapshot."""

from atlas import *
from bs4 import BeautifulSoup
import requests, sys
from concurrent.futures import ThreadPoolExecutor


def fetch(r):
    n = int(r[0])
    link = r[5]
    x = requests.get(link, timeout=35)
    x.raise_for_status()
    content = x.content
    if content.startswith(b"%PDF"):
        return n, "Document online • check tables manually"
    return n, " ".join(
        " ".join(BeautifulSoup(content, "html.parser").stripped_strings).split()
    )


def verify(web):
    import itertools

    raw = web[43]
    lines = raw.replace("**", "").split("|")
    for j, (g, s, m, values) in enumerate(panels):
        if g in ["D", "R"]:
            if g == "D":
                for name, y in zip(dist, values):
                    ix = max(i for i, k in enumerate(lines) if k.strip() == name)
                    assert float(lines[ix + [4, 1, 2, 3, 5][j]]) == y
            else:
                k = [
                    "MMLU (Pass@1)",
                    "MMLU-Pro (EM)",
                    "SimpleQA (Correct)",
                    "IF-Eval (Prompt Strict)",
                    "C-SimpleQA (Correct)",
                    "SWE Verified (Resolved)",
                    "Aider-Polyglot (Acc.)",
                ][j - 5]
                ix = next(i for i, x in enumerate(lines) if x.strip() == k)
                assert [float(lines[ix + 3]), float(lines[ix + 6])] == values
        else:
            t = web[groups[g][1]]
            if s == "tau-bench":
                t = re.sub(r"[(][0-9.]+%[)] ", "", t)
            token = " ".join(f"{x:.1f}%" for x in values)
            assert token in t, (s, m, token)
            if g == "A":
                assert s in t
    for r in runs[1:]:
        for x in [r[8], r[6], r[5]]:
            assert str(x) in web[74]
    assert "2026-12-18|4.1820" in web[46]
    for i, r in enumerate(prices[1:5], 1):
        l = prices[i + 4]
        line = r[0].split()[0] + "".join(
            f" Short ${r[j]:.2f} Long ${l[j]:.2f}" for j in [1, 2, 3]
        )
        assert line in web[54], line
    print(
        "Checked source score sequences, Aider cost/time, exchange observation and current standard rates"
    )


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        web = dict(
            pool.map(
                fetch,
                [r for r in sources[1:] if int(r[0]) in [43, 46, 48, 52, 54, 59, 74]],
            )
        )
    verify(web)
