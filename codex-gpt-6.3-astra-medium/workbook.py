from atlas import *
import xlsxwriter as xl
from xlsxwriter.utility import xl_range
import textwrap


def build():
    b = xl.Workbook("data/stage.xlsx")

    def fmt(bg, fg="#10243E", bold=False, num="General"):
        return b.add_format(
            dict(
                font_name="Inter",
                font_size=10,
                bg_color=bg,
                font_color=fg,
                bold=bold,
                text_wrap=True,
                valign="vcenter",
                num_format=num,
            )
        )

    navy = fmt("#10243E", "white", True)
    teal = fmt("#087F83", "white", True)
    normal = [fmt(x) for x in ("#F2F5F8", "#FFFFFF")]
    inputcell = fmt("#FFEFCE")
    money = fmt("#E2F4F2", num='"USD "0.0000')
    names = "Overview Model_Database Benchmark_Results Reasoning Mathematics Coding Multimodal Agentic Reliability API_Pricing Cost_Calculator Performance_Index Hardware Energy_Analysis Historical_Data Sources Data_Dictionary Validation".split()
    sheets = [b.add_worksheet(f"{i:02}_{n}") for i, n in enumerate(names, 1)]
    intro = [
        ["ATLAS   /   FIRST EDITION", "How to read this file"],
        [
            "Research boundary",
            "26 December 2026 • Muhamad Marzuki • dated observations, no inferred current availability.",
        ],
        [
            "02  /  Catalogue",
            "One row per identifier. Size in billions includes nominal names. Evidence vintage may be a paper date.",
        ],
        [
            "03–09  /  Results",
            "Filter by panel, suite and variant together. Long context is in 03. Each score is in percentage points on a 0–100 scale.",
        ],
        [
            "10–11  /  Prices",
            "Select a model and tier in B2 of sheet 11. Gold cells are editable. Use separate runs for mixed tiers.",
        ],
        ["12  /  Comparability", "No composite. Each panel has its own conditions."],
        [
            "13–15  /  Engineering",
            "Peak specifications, hypothetical energy and publication timeline.",
        ],
        [
            "16–18  /  Audit",
            "Sources, definitions and live validation. Follow the links in sheet 16.",
        ],
        ["FX anchor", "USD 1 = MYR 4.1820 on 18 December 2026 [46]."],
        ["Regional evidence", "Working-age AI diffusion estimates [72]"],
    ] + [[r[0], f"{r[1]}% to {r[2]}% from H1 to H2 2025"] for r in regional[1:]]
    index = (
        [["Panel", "Suite", "Measure", "Models", "Rule"]]
        + [[g, s, m, len(y), "Read separately; no aggregate"] for g, s, m, y in panels]
        + [
            [g, "Aider Polyglot", "pass rate " + j, 1, "Effort variants only"]
            for g in "PQ"
            for j in "12"
        ]
    )
    dictionary = [
        ["Field", "Meaning"],
        ["N/A", "Not applicable"],
        ["N/D", "Not disclosed"],
        ["N/V", "Not verified in this snapshot. Do not impute."],
        ["live", "Undated or changing page, checked on access date"],
        [
            "Vintage",
            "Publication or observation vintage, separate from evaluation date",
        ],
        ["Score (%)", "Source percentage. Higher is better within each task."],
        [
            "B / K / M",
            "Billion / thousand / million. Context labels follow provider conventions.",
        ],
        ["Hit", "A cached input token included in total input."],
        [
            "Panel",
            "D distilled, R main, V vision family, G GPT-5.5 release, A Astra release, P and Q Aider commits.",
        ],
        [
            "Mean load fraction",
            "Average IT power as a share of IT capacity, including idle draw.",
        ],
        ["PUE", "Total facility energy divided by IT energy"],
        ["CI", "Confidence interval, where verified for this run."],
        ["Terms", "Check source licence and base model before reuse."],
        ["Service", "Hosted access documented. No claim about a downloadable licence."],
    ]
    calc = [
        ["Monthly calculator", "Value", "Instructions and assumptions"],
        [
            "Model and rate",
            prices[1][0],
            "Select short or long by request. Launch is historical.",
        ],
        ["Input tokens", 10000000, "Includes cache hits."],
        ["Output tokens", 2000000, "Include all billed reasoning once."],
        ["Cache hits", 0, "Subset of input. No explicit cache writes assumed."],
        ["MYR per USD", fx, "18 Dec 2026 [46]. Replace with settlement rate."],
        [
            "Extras USD",
            0,
            "Tools, explicit writes or fixed charges outside token totals.",
        ],
        [
            "Fresh input USD",
            "=(B3-B5)*VLOOKUP(B2,'10_API_Pricing'!$A$2:$D$12,2,0)/1000000",
            "Standard service, excluding tax.",
        ],
        [
            "Generated USD",
            "=B4*VLOOKUP(B2,'10_API_Pricing'!$A$2:$D$12,3,0)/1000000",
            "All billed output.",
        ],
        [
            "Hits USD",
            "=B5*VLOOKUP(B2,'10_API_Pricing'!$A$2:$D$12,4,0)/1000000",
            "Read rate only.",
        ],
        [
            "Monthly USD",
            '=IF(AND(B3>=B5,B5>=0,B4>=0,B6>0,B7>=0),SUM(B7:B10),"Invalid inputs")',
            "Check input validity before use.",
        ],
        ["Annual USD", '=IF(ISNUMBER(B11),B11*12,"Check")', "Flat usage and price."],
        ["Monthly MYR", '=IF(ISNUMBER(B11),B11*B6,"Check")', "No conversion fees."],
        ["Annual MYR", '=IF(ISNUMBER(B12),B12*B6,"Check")', "Flat exchange rate."],
        [
            "Threshold",
            "272,000",
            "Above this many input tokens per request, use long for all tokens on applicable models [54].",
        ],
    ]
    checks = [["Test", "Actual", "Expected", "Status"]]
    for label, formula, target in [
        ("Scores", "COUNT('03_Benchmark_Results'!E2:E99)", 98),
        ("Models", "COUNTA('02_Model_Database'!B2:B49)", 48),
        ("Sources", "COUNTA('16_Sources'!A2:A75)", 74),
        ("Negative prices", "COUNTIF('10_API_Pricing'!B2:D12,\"<0\")", 0),
        ("Above 100", "COUNTIF('03_Benchmark_Results'!E2:E99,\">100\")", 0),
        ("Valid monthly bill", "ISNUMBER('11_Cost_Calculator'!B11)*1", 1),
    ]:
        j = len(checks) + 1
        checks.append([label, "=" + formula, target, f'=IF(B{j}=C{j},"PASS","CHECK")'])
    b.define_name("RateList", "='10_API_Pricing'!$A$2:$A$12")
    for i, rows in enumerate(
        [intro, models, bench]
        + [[bench[0]] + [r for r in bench[1:] if r[1] == n] for n in names[3:9]]
        + [prices, calc, index, hw, energy, history, sources, dictionary, checks],
        1,
    ):
        sh = sheets[i - 1]
        sh.freeze_panes(1, 1)
        sh.set_tab_color("#087F83" if i in (1, 11, 18) else "#2457A6")
        sh.hide_gridlines(2)
        widths = [
            min(
                53,
                max(
                    16,
                    max(len(str(r[k])) for r in rows if not str(r[k]).startswith("="))
                    + 4,
                ),
            )
            for k in range(len(rows[0]))
        ]
        if i == 11:
            widths = [26, 35, 58]
        if i in [1, 17]:
            widths = [31, 78]
        if i == 16:
            widths = [10, 32, 62, 22, 18, 52, 27, 25, 55, 38, 24]
        for k, w in enumerate(widths):
            sh.set_column(k, k, w)
        if i != 11:
            sh.autofilter(0, 0, len(rows) - 1, len(widths) - 1)
        for j, row in enumerate(rows):
            h = 1
            for k, x in enumerate(row):
                f = normal[j % 2] if j else navy
                if j and i == 11 and k == 1:
                    f = (
                        inputcell
                        if j <= 6
                        else (
                            fmt(
                                "#E2F4F2",
                                num=('"MYR "' if j >= 12 else '"USD "') + "#,##0.00",
                            )
                            if j < 14
                            else f
                        )
                    )
                if j and i == 10 and 1 <= k <= 3:
                    f = money
                if j and i == 14:
                    if k == 1:
                        f = fmt("#E2F4F2", num="0%")
                    if k in [4, 5]:
                        x = (
                            ("=A%d*B%d*C%d" % ((j + 1,) * 3))
                            if k == 4
                            else f"=ROUND(E{j+1}*D{j+1},0)"
                        )
                if isinstance(x, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", x):
                    x = datetime.datetime.fromisoformat(x)
                    f = fmt("#F2F5F8", num="yyyy-mm-dd")
                if not str(x).startswith("="):
                    h = max(h, len(textwrap.wrap(str(x), int(widths[k] * 0.76))))
                if str(x).startswith("https://"):
                    sh.write_url(j, k, x, fmt("#E7F3FA", "#2457A6"))
                else:
                    sh.write(j, k, x, f)
            sh.set_row(j, max(32, 17 * h + 8))
        sh.set_landscape()
        sh.fit_to_pages(1, 0)
        sh.repeat_rows(0)
        if i == 11:
            sh.data_validation("B2", dict(validate="list", source="=RateList"))
            sh.data_validation(
                "B3:B4", dict(validate="integer", criteria=">=", value=0)
            )
            sh.data_validation(
                "B5",
                dict(validate="integer", criteria="between", minimum=0, maximum="=B3"),
            )
            sh.data_validation("B6", dict(validate="decimal", criteria=">", value=0))
        if i == 12:
            sh.write_row(35, 0, runs[0], navy)
            sh.set_row(35, 36)
            for j, row in enumerate(runs[1:], 36):
                sh.write_row(j, 0, row, normal[j % 2])
                sh.write_formula(j, 7, f"=G{j+1}/E{j+1}", fmt("#E2F4F2", num="0.00000"))
                sh.set_row(j, 28)
            sh.set_column(5, 8, 20)
        if i == 18:
            sh.conditional_format(
                "D2:D7",
                dict(
                    type="cell",
                    criteria="==",
                    value='"PASS"',
                    format=b.add_format({"bg_color": "#B9E4DB"}),
                ),
            )
    b.close()


if __name__ == "__main__":
    build()
