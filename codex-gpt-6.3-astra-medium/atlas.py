import csv, os, datetime, json, re
from pathlib import Path

out = Path("output")
base = "AI_Research_Report"
book = "AI_Benchmark_Database"


def save(path, rows):
    with open(path, "w") as f:
        csv.writer(f).writerows(rows)


sources = [r[1:] for r in csv.reader(open("data/raw/sources.csv"))]


def cite(n):
    return f"[{n}]"


def date(n):
    return sources[n][3]


models = [
    [
        "Developer",
        "Model",
        "Source",
        "Architecture / feature",
        "Total B",
        "Active B",
        "Context tokens",
        "Terms / access",
        "Use or caveat",
        "Evidence vintage",
        "Release date",
        "Output limit",
        "Tools",
        "Structured output",
        "Throughput",
        "First token",
        "Weights",
        "API",
    ]
]


def add(r):
    r += ["N/V"] * (9 - len(r))
    n = int(r[2])
    r[2] = cite(n)
    models.append(
        r
        + [
            date(n),
            date(n) if n in (47, 52, 53) or r[1] == "GPT-5.5" else "N/V",
            "N/V",
            "Tested" if n in [52, 48] else "N/V",
            "N/V",
            "N/V",
            "N/V",
            "Published" if n in [43, *range(60, 71)] else "N/V",
            "Listed" if n in [49, 52, 54] else "N/V",
        ]
    )


for l in open("data/raw/models.txt"):
    add(l.strip().split("|"))
small = ["Qwen-1.5B", "Qwen-7B", "Qwen-14B", "Qwen-32B", "Llama-8B", "Llama-70B"]
dist = ["DeepSeek-R1-Distill-" + x for x in small]
for x in dist:
    add(
        [
            "DeepSeek",
            x,
            43,
            "Distilled",
            x.split("-")[-1][:-1],
            "N/V",
            "N/V",
            "See base terms",
            "Nominal size",
        ]
    )
v = ["gpt-4.1", "gpt-4.1-mini", "gpt-4.1-nano"]
modern = ["gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "gpt-6-luna"]
for x in v + modern:
    add(
        [
            "OpenAI",
            x,
            52 if x in v else 54,
            "N/V",
            "N/V",
            "N/V",
            "1M" if x in v else "N/V",
            "Service",
            "Vision and text" if x in v else "Standard API",
        ]
    )
groups = {
    "D": (dist, 43, "Distilled §4"),
    "R": (["DeepSeek-V3", "DeepSeek-R1"], 43, "Main §4"),
    "V": (v, 52, "Appendix"),
    "G": (["GPT-5.5", "GPT-5.4"], 48, "Evaluations"),
    "A": (modern[:1], 59, "Opening table"),
}
bench = [
    [
        "Model",
        "Domain",
        "Suite",
        "Variant / metric",
        "Score (%)",
        "Panel",
        "Source",
        "Vintage",
        "Evaluator / publisher",
        "Locator",
        "Effort",
        "Tools",
        "Scaffold",
        "Sampling or conditions",
        "Evaluation date",
        "Run N",
        "CI",
        "Direction",
        "Evidence",
        "Restriction",
    ]
]
panels = []
for line in open("data/raw/panels.txt"):
    g, c, s, m, raw = line.strip().split("|")
    names, n, loc = groups[g]
    vals = list(map(float, raw.split()))
    assert len(vals) == len(names)
    panels.append((g, s, m, vals))
    for name, y in zip(names, vals):
        tools = "Task environment" if c == "Agentic" or s == "SWE-bench" else "N/V"
        setting = (
            "5 runs, default user"
            if s == "tau-bench"
            else (
                "32,768 ceiling; sampling tasks 64 draws for pass@1, T 0.6, p 0.95"
                if n == 43
                else "Research environment" if n == 48 else "N/V"
            )
        )
        bench.append(
            [
                name,
                c,
                s,
                m,
                y,
                g,
                cite(n),
                date(n),
                sources[n][1],
                loc,
                "xhigh" if g == "G" else "N/V",
                tools,
                "N/V",
                setting,
                "N/V",
                "N/V",
                "N/V",
                "Higher",
                "Developer publication",
                (
                    "Descriptive only; scaffold not matched"
                    if tools != "N/V" or g == "A"
                    else "Same panel, suite and variant only"
                ),
            ]
        )
add(
    [
        "DeepSeek",
        "DeepSeek-V3.2-Exp",
        74,
        "N/V",
        "N/V",
        "N/V",
        "N/V",
        "Service",
        "Chat and Reasoner",
    ]
)
runs = [
    [
        "Mode",
        "Date",
        "Cases",
        "Pass 1",
        "Pass 2",
        "Seconds/case",
        "Cost USD",
        "USD/pass",
        "Commit",
    ]
]
for r in csv.DictReader(open("data/raw/aider.csv")):
    name, mode = r["model"].split(" (")
    mode = mode.rstrip(")")
    gp = name == "gpt-5"
    n = int(r["test_cases"])
    if gp:
        name = "GPT-5"
    paid = float(r["total_cost"])
    passed = int(r["pass_num_2"])
    runs.append(
        [
            mode,
            r["date"],
            n,
            int(r["pass_num_1"]),
            passed,
            float(r["seconds_per_case"]),
            paid,
            round(paid / passed, 5),
            r["commit_hash"],
        ]
    )
    for j in "12":
        result = float(r["pass_rate_" + j])
        assert round(int(r["pass_num_" + j]) * 100 / n, 1) == result
        bench.append(
            [
                name,
                "Coding",
                "Aider Polyglot",
                "pass rate " + j,
                result,
                "P" if gp else "Q",
                "[74]",
                r["date"],
                "Aider",
                "Detail view",
                mode,
                "Test runner",
                "Aider diff " + r["commit_hash"],
                "Published run",
                r["date"],
                n,
                "N/V",
                "Higher",
                "Independent maintainer",
                "Within commit and stage only",
            ]
        )
save("data/processed/aider.csv", runs)
prices = [
    ["Model / tier", "Input USD/M", "Output USD/M", "Hit USD/M", "Evidence", "Source"]
]
for names, tag, rates, n in [
    (modern, "short", [(8, 40, 0.4), (2, 10, 0.1), (1, 5, 0.05), (0.1, 0.5, 0.01)], 54),
    (
        modern,
        "long",
        [(16, 60, 0.8), (4, 15, 0.2), (2, 7.5, 0.1), (0.2, 0.75, 0.02)],
        54,
    ),
    (v, "launch", [(2, 8, 0.5), (0.4, 1.6, 0.1), (0.1, 0.4, 0.025)], 52),
]:
    for name, r in zip(names, rates):
        prices.append(
            [name + " " + tag, *r, "2026-12-26" if n == 54 else date(n), cite(n)]
        )
fx = 4.182


def cost(i, o, h=0, row=1):
    a, b, c = prices[row][1:4]
    return (i - h) * a + o * b + h * c


work = [
    [
        "Illustration",
        "Input M",
        "Output M",
        "Astra USD",
        "Astra MYR",
        "Sol USD",
        "Luna USD",
    ]
]
for name, i, o in [
    ("Student", 1, 0.2),
    ("Researcher", 4, 1),
    ("Developer", 10, 2),
    ("Small firm", 20, 4),
    ("Coding agent", 50, 10),
    ("Enterprise", 100, 20),
]:
    work.append(
        [
            name,
            i,
            o,
            cost(i, o),
            round(cost(i, o) * fx, 2),
            cost(i, o, row=2),
            cost(i, o, row=4),
        ]
    )
hw = [
    ["Accelerator", "GB", "Peak TB/s", "Source"],
    ["H100 SXM", 80, 3.35, "[45]"],
    ["H100 NVL", 94, 3.9, "[45]"],
    ["MI300X", 192, 5.3, "[73]"],
]
energy = [
    [
        "IT capacity MW",
        "Mean load fraction",
        "PUE",
        "Hours",
        "Facility MW",
        "Annual MWh",
    ]
]
for f in [0.4, 0.65, 0.9]:
    for p in [1.15, 1.35, 1.55]:
        energy.append([10, f, p, 8760, round(10 * f * p, 3), round(10 * f * p * 8760)])
regional = [
    ["Economy", "H1 2025 %", "H2 2025 %", "Source"],
    ["Viet Nam", 21.2, 23.5, "[72]"],
    ["Malaysia", 18.3, 19.7, "[72]"],
    ["Philippines", 17.1, 18.3, "[72]"],
]
history = [["Date", "Publication", "Source"]] + [
    [date(n), sources[n][2], cite(n)]
    for n in [1, 2, 35, 3, 37 - 1, 6, 8, 12, 13, 52, 53, 48, 47]
]


def validate():
    assert len({r[1] for r in models}) == len(models)
    assert (
        len(set(r[0] for r in sources))
        == len(sources)
        == len(set(r[5] for r in sources))
    )
    for i, r in enumerate(sources[1:], 1):
        assert int(r[0]) == i and r[5].startswith("https://")
        if r[3] != "live":
            assert datetime.date.fromisoformat((r[3] + "-01-01")[:10]) <= datetime.date(
                2026, 12, 26
            )
    assert len(set((r[0], r[2], r[3], r[5], r[10]) for r in bench)) == len(bench)
    assert all(
        0 <= r[4] <= 100 and r[0] in {x[1] for x in models} and all(str(k) for k in r)
        for r in bench[1:]
    )
    assert min(min(r[1:4]) for r in prices[1:]) >= 0 and cost(10, 2, 5) == 122
    for key, arr in dict(
        models=models,
        benchmarks=bench,
        pricing=prices,
        hardware=hw,
        historical_progress=history,
        workloads=work,
        energy=energy,
        diffusion=regional,
    ).items():
        save("data/processed/" + key + ".csv", arr)
    save(out / (book + ".csv"), bench)
    save(out / "Research_Sources.csv", sources)
    print(len(models) - 1, len(bench) - 1, len(set(r[2] for r in bench[1:])))


if __name__ == "__main__":
    validate()
