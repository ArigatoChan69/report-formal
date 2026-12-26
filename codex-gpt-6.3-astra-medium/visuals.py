from atlas import *
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

mpl.rcParams.update(
    {"font.family": "DejaVu Sans", "font.size": 10, "svg.hashsalt": "atlas"}
)
navy, blue, teal, gold, grey, pale = (
    "#10243E",
    "#2457A6",
    "#087F83",
    "#B88934",
    "#526071",
    "#F2F5F8",
)
pictures = {}
tables = {}


def chart(k, title, source, labels, series, unit, limit=None):
    pictures[k] = [title, source, labels, series, unit, limit]


def flow(k, title, source, *rows):
    pictures[k] = [title, source, rows]


def table(k, title, source, rows):
    tables[k] = [title, source, rows]


flow(
    "scope",
    "Where an engineering decision can fail",
    "Conceptual workflow • 2026 [4], [21]",
    ["Read", "Extract limit", "Check units", "Sign off"],
    ["Revision", "Duty cycle", "Derating", "Authority"],
)
table(
    "evidence",
    "Rules for admitting evidence",
    "Editorial method • December 2026",
    [
        ["Evidence", "Admit when", "Exclude or qualify"],
        ["Model", "Identifier in primary record", "Unconfirmed product alias"],
        ["Score", "Task and measure specified", "Unknown run conditions flagged"],
        ["Price", "Unit and service tier known", "Unspecified discounts"],
        ["Forecast", "Vintage and scope stated", "No historical relabelling"],
    ],
)
for k, title, rr in [
    (
        "early",
        "Public research milestones • 2017–2021",
        [
            (1, "Transformer", "Parallel attention"),
            (2, "BERT", "Bidirectional encoding"),
            (35, "RoBERTa", "Training design"),
            (3, "GPT-3", "In-context examples"),
            (36, "CLIP", "Image–text alignment"),
        ],
    ),
    (
        "late",
        "Selected milestones • 2022–2026",
        [
            (6, "InstructGPT", "Human feedback"),
            (8, "GPT-4", "Visual input"),
            (12, "DeepSeek-V3", "Sparse scaling"),
            (13, "DeepSeek-R1", "Reasoning training"),
            (48, "GPT-5.5", "Tool evaluations"),
            (47, "Claude 5.6", "Design and coding"),
        ],
    ),
]:
    table(
        k,
        title,
        "First submissions or announcements • sources in rows",
        [["Date", "System", "Contribution", "Ref."]]
        + [[date(n), x, y, cite(n)] for n, x, y in rr],
    )
flow(
    "attention",
    "A decoder block, simplified",
    "Conceptual • after [1], 2017. One attention head inside a decoder block.",
    ["Tokens", "Embeddings", "Masked heads", "Projection"],
    ["Block input", "Attention", "Feed-forward", "Next block"],
)
flow(
    "training",
    "Learning and serving follow different paths",
    "Conceptual • 2022–25 [6], [13], [58]",
    ["Examples", "Pre-train", "Fine-tune", "Align"],
    ["Request", "Generate", "Check", "Respond"],
)
flow(
    "routing",
    "Dense and sparse feed-forward paths",
    "Conceptual • 2021–24 [5], [55]. Selected expert outputs are combined.",
    ["Dense input", "All units", "Projection", "Output"],
    ["Sparse input", "Router", "Selected units", "Combine"],
)
table(
    "hosted",
    "Hosted services by use case",
    "Provider documentation • 26 December 2026",
    [
        ["Service model", "Evidence to examine", "Ref."],
        ["Claude Opus 5.6", "Chart reading and design", "[47]"],
        ["Gemini 4 Neon", "Document and video input", "[49]"],
        ["Nova 2 Sonic", "Speech interaction", "[71]"],
        ["GPT-6.3 Astra", "Multi-stage coding", "[59]"],
    ],
)
chart(
    "active",
    "How many parameters are active?",
    "Model reports • 2024–25 [12], [30], [31], [55]",
    ["Mixtral", "DeepSeek-V2", "DeepSeek-V3", "Kimi K2"],
    {"Total": [47, 236, 671, 1000], "Active": [13, 21, 37, 32]},
    "Parameters (billions)",
)
table(
    "local",
    "Local candidates at different scales",
    "Papers and cards • checked December 2026",
    [
        ["Model", "Size, B", "Question to test", "Ref."],
        ["phi-1.5", "1.3", "Can it classify short notes?", "[38]"],
        ["phi-3-mini", "3.8", "Does it fit the device?", "[27]"],
        ["Qwen3-8B", "8.2", "Does thinking help?", "[60]"],
        ["Command R v01", "35", "Do terms permit use?", "[62]"],
    ],
)
flow(
    "protocol",
    "A comparison must pass each check",
    "Editorial method • 2026 [26], [40]",
    ["Same items", "Same metric", "Same tools", "Same budget"],
    ["Fix split", "Fix grader", "Fix scaffold", "Compare"],
)
table(
    "threats",
    "Threats to a reproducible result",
    "Evaluation literature [20], [39], [40]",
    [
        ["Threat", "Warning sign", "Control"],
        ["Saturation", "Little headroom", "Harder held-out set"],
        ["Leakage", "Near-duplicate solutions", "Time-stamped items"],
        ["Selection", "Best run only", "Register attempts"],
        ["Judge bias", "Order changes result", "Blind and reverse"],
        ["Dependency", "Repeated near-twins", "Group by task"],
    ],
)


def panel(k, title, src, labels, indices, unit):
    chart(k, title, src, labels, {name: panels[j][3] for name, j in indices}, unit, 100)


ds = "DeepSeek • distilled students, 2025 [43]. Labels identify base and nominal size."
for k, title, j in [
    ("gpqa", "GPQA Diamond • scientific reasoning", 0),
    ("code", "LiveCodeBench • programming tasks", 4),
]:
    panel(k, title, ds, small, [("Single draw", j)], "Pass@1 (%)")
panel(
    "aime",
    "AIME 2024 • the effect of answer selection",
    ds,
    small,
    [("Pass@1", 1), ("Consensus@64", 2)],
    "Score (%) • separate scoring rules",
)
vl = ["GPT-4.1", "4.1 mini", "4.1 nano"]
panel(
    "vision",
    "Vision results within the GPT-4.1 family",
    "OpenAI • 14 April 2025 [52]. Compare within each series.",
    vl,
    [("MMMU", 12), ("MathVista", 13)],
    "Reported score (%)",
)
panel(
    "context",
    "Finding two references in a long conversation",
    "OpenAI • MRCR, 14 April 2025 [52]. Each length is a separate test.",
    vl,
    [("128k tokens", 16), ("1M tokens", 17)],
    "MRCR score (%)",
)
table(
    "agents",
    "Agent tasks in the GPT-5.5 release",
    "OpenAI • 23 April 2026 [48]. xhigh effort, framework equivalence unverified.",
    [["Task", "Variant", "GPT-5.5", "GPT-5.4"]]
    + [[s, m, *[str(z) + "%" for z in y]] for _, s, m, y in panels[22:25]],
)
panel(
    "facts",
    "Correct answers and strict instruction following",
    "DeepSeek • main table, 2025 [43]. Read each measure independently.",
    ["V3", "R1"],
    [("SimpleQA", 7), ("IFEval strict", 8), ("C-SimpleQA", 9)],
    "Reported score (%)",
)
chart(
    "rates",
    "Standard short-request token rates",
    "OpenAI • 26 December 2026 [54]. Excludes writes and tools.",
    ["6.3 Astra", "6.2 Sol", "6.1 Terra", "6 Luna"],
    {k: [r[i] for r in prices[1:5]] for i, k in [(1, "New input"), (2, "Output")]},
    "USD per million tokens",
)
table(
    "budgets",
    "Monthly token scenarios • GPT-6.3 Astra",
    "Illustrative • volumes in millions, short tier [54], FX [46].",
    [["User", "Input M", "Output M", "USD", "MYR"]]
    + [[r[0], r[1], r[2], f"{r[3]:,.2f}", f"{r[4]:,.2f}"] for r in work[1:]],
)
chart(
    "cache",
    "Developer bill under different cache hit rates",
    "Illustration • 10M input, 2M output, Astra short [54], December 2026.",
    [f"{v}%" for v in [0, 25, 50, 75, 100]],
    {"Monthly bill": [cost(10, 2, h) for h in (0, 2.5, 5, 7.5, 10)]},
    "USD per month • share of input cached at left",
)
chart(
    "memory",
    "Accelerator memory per device",
    "Vendor specifications [45], [73] • checked 26 December 2026.",
    [r[0] for r in hw[1:]],
    {"Memory": [r[1] for r in hw[1:]]},
    "Device memory (GB)",
)
flow(
    "power",
    "Facility boundary and energy flows",
    "Engineering illustration • 2026. The site meter includes all three branches.",
    ["Supply", "Site meter", "IT meter", "Servers"],
    ["Site total", "Overheads", "Cooling", "Heat rejection"],
)
chart(
    "sensitivity",
    "Annual electricity at three IT load fractions",
    "Hypothetical site • 10 MW IT capacity, 8,760 hours. Rounded to 0.1 GWh.",
    ["40% load", "65% load", "90% load"],
    {
        f"PUE {energy[i][2]}": [round(r[5] / 1000, 1) for r in energy[i::3]]
        for i in (1, 2, 3)
    },
    "Annual facility energy (GWh)",
)
table(
    "trial",
    "A randomised trial of coding assistance",
    "Becker et al. • early 2025 tools [57]",
    [
        ["Study element", "Reported observation"],
        ["Participants", "16 experienced open-source developers"],
        ["Workload", "246 tasks in familiar repositories"],
        ["Assignment", "AI allowed or disallowed by task"],
        ["Time with access", "19% longer on average"],
    ],
)
table(
    "engineering",
    "Proposed controls for an engineering pilot",
    "Illustrative design • no measured savings assumed",
    [
        ["Application", "Model contribution", "Acceptance test"],
        ["Solar PV", "Extract module data", "Recalculate string limits"],
        ["CAD", "Draft change notes", "Overlay drawing revisions"],
        ["Load planning", "Explain forecast", "Backtest by season"],
        ["Maintenance", "Triage alarms", "Check warning time"],
        ["Grid operation", "Summarise options", "Independent authority"],
    ],
)
chart(
    "region",
    "Estimated use of generative AI in Southeast Asia",
    "Microsoft [72] • selected economies, adjusted telemetry, 2025.",
    [r[0] for r in regional[1:]],
    {regional[0][i]: [r[i] for r in regional[1:]] for i in (1, 2)},
    "Share of working-age population (%)",
    100,
)
table(
    "risks",
    "A risk register for document assistance",
    "Illustrative controls informed by [51]",
    [
        ["Failure", "Detection", "Owner"],
        ["Wrong revision", "Check document ID", "Records lead"],
        ["Invented clause", "Open cited passage", "Reviewer"],
        ["Sensitive input", "Inspect access logs", "Data steward"],
        ["Uneven quality", "Test by language", "Evaluation lead"],
        ["Unsafe action", "Review before write", "Operator"],
    ],
)
flow(
    "gates",
    "Release and monitoring controls",
    "Suggested operating practice • 2026 [51]",
    ["Freeze build", "Replay tests", "Review", "Release"],
    ["Observe", "Log incident", "Isolate", "Roll back"],
)
table(
    "future",
    "Scenario assumptions and early evidence",
    "Author scenarios • 2027–30, informed by [44], [50], [57]",
    [
        ["Path", "Key constraint", "Signal to watch"],
        ["Conservative", "Costly verification", "Flat review time"],
        ["Moderate", "Integration capacity", "Fewer routine escalations"],
        ["Accelerated", "Power and oversight", "Reliable parallel work"],
    ],
)
chart(
    "global",
    "World data-centre electricity demand",
    "IEA • 2025 report [44]. Hatched bar is a projection for all data centres.",
    ["2024 estimate", "2030 Base Case"],
    {"Demand": [415, 945]},
    "Electricity consumption (TWh)",
)
table(
    "recommend",
    "Task-specific shortlist",
    "Within-panel selections only [43], [52], [54], [60]",
    [
        ["Need", "Candidate", "Qualification"],
        ["GPQA Diamond", "R1-Distill-Llama-70B", "Distilled cohort only"],
        ["AIME pass@1", "R1-Distill-Qwen-32B", "2024 items"],
        ["MMMU", "GPT-4.1", "April family panel"],
        ["Low token price", "GPT-6 Luna", "Short tier, check quality"],
        ["Local assistant", "Qwen3-8B", "Trial on target device"],
    ],
)
flow(
    "decision",
    "From a pilot to an operating decision",
    "Author recommendation • December 2026",
    ["Baseline", "Blind trial", "Verify", "Cost"],
    ["Accept", "Limit scope", "Monitor", "Reassess"],
)
chart(
    "independent",
    "GPT-5 on Aider’s multilingual code exercises",
    "Aider [74] • 23–25 August 2025, diff format, commit 32faf82.",
    [r[0].title() for r in runs[1:4]],
    {
        "Stage 1": [round(r[3] / r[2] * 100, 1) for r in runs[1:4]],
        "Stage 2": [round(r[4] / r[2] * 100, 1) for r in runs[1:4]],
    },
    "Cases passed (%) by reasoning effort",
    100,
)
table(
    "perpass",
    "Recorded cost of test success",
    "Aider [74] • GPT-5 in August and DeepSeek-V3.2-Exp in October 2025. Separate commits.",
    [["Run", "Mode", "Passes", "Total USD", "USD/pass"]]
    + [
        ["GPT-5" if i < 3 else "V3.2-Exp", r[0], r[4], f"{r[6]:.4f}", f"{r[7]:.5f}"]
        for i, r in enumerate(runs[1:])
    ],
)


def render(k):
    fig, ax = plt.subplots(figsize=(6.5, 3.05))
    ax.set_axis_off()
    if k == "cover":
        fig.set_size_inches(6.5, 4.2)
        fig.subplots_adjust(0, 0, 1, 1)
        ax.set(xlim=(-0.3, 10.4), ylim=(-4.6, 4.6))
        for x in np.arange(0, 10.25, 0.5):
            ax.axvline(x, color="#E6EDF2", lw=0.45)
        for y in np.arange(-4, 4.1, 0.5):
            ax.axhline(y, color="#E6EDF2", lw=0.45)
        for x, n in enumerate([1, 2, 3, 5, 4, 7, 10, 7, 13, 17, 21]):
            yy = np.linspace(-0.197 * (n - 1), 0.197 * (n - 1), n)
            for j, y in enumerate(yy):
                if x:
                    for z in prev:
                        if abs(z - y) < 1.3 or (j + x) % 6 == 1:
                            ax.plot(
                                [x - 1, x],
                                [z, y],
                                lw=0.6,
                                color=blue if x < 7 else teal,
                                alpha=0.35,
                            )
                ax.scatter(
                    x,
                    y,
                    s=38 if x < 7 else 21,
                    color=gold if (x + j) % 8 == 2 else navy if x < 5 else teal,
                    edgecolors="white",
                    linewidths=0.45,
                    zorder=3,
                )
            prev = yy
    elif k in ("attention", "routing", "power"):
        fig.set_size_inches(6.5, 2.52)
        fig.subplots_adjust(0, 0, 1, 1)
        ax.set(xlim=(0, 10), ylim=(0, 4))

        def box(x, y, label, w=1.8, tone=navy):
            ax.add_patch(
                FancyBboxPatch(
                    (x - w / 2, y - 0.36),
                    w,
                    0.72,
                    boxstyle="round,pad=.02,rounding_size=.045",
                    fc=tone,
                    ec="none",
                    zorder=3,
                )
            )
            ax.text(
                x,
                y,
                label,
                ha="center",
                va="center",
                fontsize=9,
                color="white",
                zorder=4,
            )

        def arrow(x, y, u, v, dotted=False):
            ax.annotate(
                "",
                (u, v),
                (x, y),
                arrowprops=dict(
                    arrowstyle="->",
                    lw=1.3,
                    color=gold if dotted else grey,
                    ls="--" if dotted else "-",
                    shrinkA=1,
                    shrinkB=1,
                ),
            )

        if k == "attention":
            box(0.86, 2, "Hidden state", 1.67)
            for y, t in [(3.25, "Query"), (2, "Key"), (0.75, "Value")]:
                box(3.05, y, t, 1.32, teal)
                arrow(1.7, 2, 2.36, y)
            box(5.25, 2.65, "Scaled QKᵀ", 1.7)
            arrow(3.73, 3.25, 4.37, 2.82)
            arrow(3.73, 2, 4.37, 2.48)
            box(7.42, 2.65, "Mask + softmax", 2.1)
            arrow(6.12, 2.65, 6.37, 2.65)
            arrow(7.42, 2.27, 7.42, 1.13)
            box(7.42, 0.75, "Weight values", 2.1, teal)
            arrow(3.74, 0.75, 6.35, 0.75)
            arrow(8.5, 0.75, 8.85, 0.75)
            box(9.43, 0.75, "Head", 1.08)
        elif k == "routing":
            box(0.95, 3.4, "Dense token")
            box(5.2, 3.4, "Shared feed-forward network", 4.4)
            box(9.18, 3.4, "Output", 1.5)
            arrow(1.88, 3.4, 2.98, 3.4)
            arrow(7.42, 3.4, 8.4, 3.4)
            box(0.95, 1.4, "MoE token")
            box(3, 1.4, "Router", 1.4)
            arrow(1.88, 1.4, 2.27, 1.4)
            for y, t in [(2.37, "Expert A"), (1.4, "Idle expert"), (0.43, "Expert C")]:
                box(5.33, y, t, 1.8, teal if y != 1.4 else "#66798B")
                if y != 1.4:
                    arrow(3.72, 1.4, 4.41, y)
                    arrow(6.25, y, 6.94, 1.4)
            box(7.68, 1.4, "Mix", 1.4)
            arrow(8.4, 1.4, 8.74, 1.4)
            box(9.38, 1.4, "Result", 1.18)
        else:
            box(0.93, 2, "Grid supply")
            box(3.17, 2, "Site meter", 1.78)
            arrow(1.86, 2, 2.25, 2)
            for y, t, v in [
                (3.25, "IT meter", "Servers and network"),
                (2, "Cooling plant", "Pumps and fans"),
                (0.75, "Other loads", "Conversion losses"),
            ]:
                box(5.83, y, t, 2.05, teal)
                arrow(4.08, 2, 4.78, y)
                box(8.57, y, v, 2.78)
                arrow(6.87, y, 7.16, y)
    elif len(pictures[k]) == 3:
        fig.set_size_inches(6.5, 1.98)
        fig.subplots_adjust(0, 0, 1, 1)
        ax.set(xlim=(0, 4), ylim=(0, 2))
        for i, row in enumerate(pictures[k][2]):
            y = 1.46 - i * 0.92
            for j, s in enumerate(row):
                ax.add_patch(
                    FancyBboxPatch(
                        (j + 0.018, y - 0.32),
                        0.84,
                        0.64,
                        boxstyle="round,pad=.01,rounding_size=.045",
                        fc=navy if not i else "#D9EFEE",
                        ec="none",
                    )
                )
                ax.text(
                    j + 0.438,
                    y,
                    s,
                    ha="center",
                    va="center",
                    fontsize=9,
                    color="white" if not i else navy,
                )
                if j < 3:
                    ax.annotate(
                        "",
                        (j + 1.018, y),
                        (j + 0.86, y),
                        arrowprops=dict(
                            arrowstyle="->", lw=1, color=teal, shrinkA=1, shrinkB=1
                        ),
                    )
    else:
        _, _, labels, series, unit, lim = pictures[k]
        ax.set_axis_on()
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DFE7EF", lw=0.65)
        fig.subplots_adjust(0.235, 0.208, 0.91, 0.85)
        y = np.arange(len(labels))
        m = len(series)
        h = 0.77 / m
        for i, (name, vals) in enumerate(series.items()):
            bars = ax.barh(
                y + h * (i - (m - 1) / 2),
                vals,
                height=h * 0.85,
                color=[teal, blue, gold][i],
                label=name,
            )
            if k == "global":
                bars[1].set_hatch("////")
                bars[1].set_edgecolor("white")
            ax.bar_label(
                bars,
                labels=[f"{v:g}" for v in vals],
                padding=3,
                fontsize=8.7,
                color=navy,
            )
        ax.set_yticks(y, labels)
        ax.invert_yaxis()
        ax.set_xlim(0, lim or max(map(max, series.values())) * 1.12)
        ax.set_xlabel(unit, fontsize=9, color=grey)
        ax.tick_params(length=0, pad=5, colors=navy, labelsize=9)
        if m > 1:
            ax.legend(
                loc="lower center",
                bbox_to_anchor=(0.48, 1.015),
                ncol=m,
                frameon=False,
                fontsize=9,
            )
    fig.savefig("assets/" + k + ".svg", metadata={"Date": None})
    fig.savefig("assets/" + k + ".png", dpi=340)
    plt.close()


if __name__ == "__main__":
    Path("data/processed/figures.json").write_text(json.dumps(pictures, indent=2))
    for k in ["cover", *pictures]:
        render(k)
    print(len(pictures), len(tables))
