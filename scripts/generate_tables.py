#!/usr/bin/env python3
"""Generate clean, report-ready summary tables as JSON for insertion into the ODT report."""

import json
from pathlib import Path
import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = DATA_DIR / "cleaned"
PROC_DIR = DATA_DIR / "processed"
RESEARCH_DIR = BASE_DIR / "research"


def build_tables() -> None:
    cfg = yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))
    fx = float(cfg["currency"]["usd_to_myr"])

    models = pd.read_csv(DATA_DIR / "models.csv", keep_default_na=False)
    benches = pd.read_csv(DATA_DIR / "benchmarks.csv", keep_default_na=False)
    pricing = pd.read_csv(DATA_DIR / "pricing.csv", keep_default_na=False)
    hw = pd.read_csv(DATA_DIR / "hardware.csv", keep_default_na=False)
    workloads = pd.read_csv(PROC_DIR / "workload_scenarios.csv", keep_default_na=False)
    comp = pd.read_csv(PROC_DIR / "composite_index.csv", keep_default_na=False)
    energy_sens = pd.read_csv(PROC_DIR / "datacentre_energy_sensitivity.csv", keep_default_na=False)
    regional = pd.read_csv(CLEAN_DIR / "regional_metrics.csv", keep_default_na=False)

    tables = {}

    # Table 1: Frontier Model Specifications (Concise Main-Body Comparison)
    front_ids = [
        "gpt-6.3-astra", "gpt-5-2025-08-07", "claude-opus-5-6", "claude-sonnet-5-6",
        "gemini-3.1-pro-preview", "gemini-3-flash", "deepseek-v4-pro-0813", "deepseek-r1",
        "llama-4-maverick-17b-128e", "qwen3-235b-a22b", "qwen3.8-max", "mistral-large-3",
        "grok-4.6", "kimi-k2-thinking", "phi-4",
    ]
    t1_df = models[models["model_id"].isin(front_ids)][
        ["model_name", "developer", "release_date", "architecture", "total_params_b", "active_params_b", "context_k", "open_weight", "licence"]
    ].copy()
    t1_df["context_k"] = t1_df["context_k"].apply(lambda x: f"{float(x):,.0f}K")
    tables["T01_frontier_specs"] = {
        "caption": "Table 1: Selected Frontier and Open-Weight AI Model Specifications (2024–2026)",
        "headers": ["Model", "Developer", "Release", "Arch.", "Total (B)", "Active (B)", "Context", "Open-Wt", "Licence"],
        "rows": t1_df.values.tolist(),
        "source": "Sources: Official model cards and technical reports [S12–S27]. N/D = Not disclosed.",
    }

    # Table 2: Benchmark Suite Overview & Saturation Status
    t2_rows = [
        ["GPQA Diamond", "v1.0", "PhD Science", "Accuracy (%)", "Pass@1, tool-free", "Near-saturated (97.0%)", "[S12, S16]"],
        ["Humanity's Last Exam", "Full Multimodal", "General Reasoning", "Accuracy (%)", "2,500+ expert Qs", "Active frontier (54.8%)", "[S35]"],
        ["ARC-AGI-2", "v2 Public Eval", "Fluid Abstraction", "Accuracy (%)", "Few-shot grid logic", "Rapidly scaling (95.8%)", "[S34]"],
        ["AIME 2025", "2025", "Mathematics", "Accuracy (%)", "30 competition items", "Saturated (100%)", "[S11, S27]"],
        ["SWE-bench Verified", "v1.0 / Mini-SWE", "Software Eng.", "Resolved (%)", "500 GitHub issues", "Nearing ceiling (97.0%)", "[S33]"],
        ["MMMU-Pro", "10-Option", "Multimodal", "Accuracy (%)", "Vision-heavy college", "Active frontier (85.8%)", "[S12, S16]"],
        ["OSWorld-Verified", "v2 Verified", "Computer Use", "Success (%)", "Live OS GUI + Bash", "Above human (82.8%)", "[S36]"],
        ["SimpleQA Verified", "Epoch Verified", "Factuality", "Accuracy (%)", "Strict short-form", "Active frontier (94.0%)", "[S30]"],
        ["RULER", "128K Context", "Long-Context", "Accuracy (%)", "Multi-hop retrieval", "High retention (95.2%)", "[S16, S21]"],
        ["LMArena Elo", "Overall Text", "Human Preference", "Bradley-Terry", "Blind A/B voting", "Continuous (1,535 Elo)", "[S32]"],
    ]
    tables["T02_benchmark_suites"] = {
        "caption": "Table 2: Evaluated Benchmark Suites, Protocols and Saturation Status (December 2026)",
        "headers": ["Benchmark", "Version", "Domain", "Metric", "Protocol", "Status (Peak)", "Ref."],
        "rows": t2_rows,
        "source": "Sources: Independent benchmark consortia and Epoch AI [S28–S36].",
    }

    # Table 3: Category-Specific Leaders (No Incompatible Merging)
    t3_rows = [
        ["Scientific Reasoning", "GPQA Diamond (Tool-Free)", "GPT-6.3 Astra", "97.0%", "Gemini 3.1 Pro (95.4%)", "[S12, S16]"],
        ["General Reasoning", "Humanity's Last Exam (Full)", "GPT-6.3 Astra", "54.8%", "Claude Fable 5.2 (53.8%)", "[S35]"],
        ["Abstract Reasoning", "ARC-AGI-2 (Public Eval)", "GPT-6.3 Astra", "95.8%", "Gemini 3 Pro (31.1%)*", "[S34]"],
        ["Software Engineering", "SWE-bench Verified (Mini-SWE)", "Claude Opus 5.6", "97.0%", "DeepSeek-V4 Pro (96.4%)", "[S33]"],
        ["Mathematics", "AIME 2025 (Tool-Free)", "GPT-5.6 Sol / Grok 4.6", "100.0%", "Kimi K2 Thinking (100%†)", "[S12, S27]"],
        ["Multimodal", "MMMU-Pro (10-Option)", "GPT-5.6 Sol", "85.8%", "Kimi K3.1 Pro (84.1%)", "[S12, S27]"],
        ["Computer Use", "OSWorld-Verified (v2)", "Claude Fable 5.2", "82.8%", "Claude Opus 5.6 (81.8%)", "[S36]"],
        ["Factual Reliability", "SimpleQA Verified (Epoch)", "Claude Fable 5.2", "94.0%", "Claude Opus 5.6 (89.1%)", "[S30]"],
        ["Human Preference", "LMArena Chatbot Arena", "Claude Opus 5.6", "1,535 Elo", "GPT-6.3 Astra (1,528 Elo)", "[S32]"],
        ["Composite Independent", "Artificial Analysis v5.1", "Claude Opus 5.6", "65.0", "Claude Fable 5.2 (63.5)", "[S31]"],
    ]
    tables["T03_category_leaders"] = {
        "caption": "Table 3: Independently Verified Category Leaders by Compatible Evaluation Protocol (December 2026)",
        "headers": ["Domain", "Benchmark & Protocol", "Leading Model", "Top Score", "Runner-Up / Notable", "Ref."],
        "rows": t3_rows,
        "source": "Sources: [S12–S36]. *2025 baseline shown where 2026 peers are N/V; †Kimi K2 Thinking used Python tool.",
    }

    # Table 4: Transparent Composite Index with Sensitivity Analysis
    t4_rows = []
    for _, r in comp.iterrows():
        t4_rows.append([
            str(r["rank_base"]), r["model_name"], f"{r['weight_coverage_pct']}%",
            f"{r['composite_base_score']}", f"{r['composite_equal_weights']} (#{r['rank_equal_weights']})",
            f"{r['composite_coding_heavy']} (#{r['rank_coding_heavy']})",
            str(r["aa_intelligence_index"]), str(r["lmarena_elo"]),
        ])
    tables["T04_composite_sensitivity"] = {
        "caption": "Table 4: Transparent Composite Index with Weight-Sensitivity & Coverage Disclosure",
        "headers": ["Rank", "Model", "Coverage", "Base Score", "Equal-Wt (Rk)", "Coding-Heavy (Rk)", "AA v5.1", "Elo"],
        "rows": t4_rows,
        "source": "Calculated programmatically from verified percentage benchmarks; missing scores excluded (never set to 0). Editorial weights.",
    }

    # Table 5: Current API Pricing in USD & MYR
    p_sel = pricing[pricing["model_id"].isin([
        "claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5",
        "gpt-6.3-astra", "gpt-5-2025-08-07", "o4-mini-2025-04-16",
        "gemini-3-pro", "gemini-3-flash", "deepseek-v4-pro-0813",
        "deepseek-v4.1-flash", "qwen3.8-max", "mistral-large-3", "grok-4.6", "phi-4"
    ])].sort_values("blended_usd_1m", ascending=False)
    t5_rows = []
    for _, r in p_sel.iterrows():
        t5_rows.append([
            r["model_name"], r["developer"],
            f"${float(r['input_usd_1m']):.2f}", f"${float(r['output_usd_1m']):.2f}",
            f"RM {float(r['blended_myr_1m']):.2f}", str(r["cached_input_usd_1m"]),
            f"{r['throughput_tps']} t/s", r["open_weight"],
        ])
    tables["T05_api_pricing"] = {
        "caption": f"Table 5: Verified API Pricing (USD & MYR at BNM Rate {fx} on 24 Dec 2026) and Throughput",
        "headers": ["Model", "Developer", "In ($/1M)", "Out ($/1M)", "Blended (RM/1M)", "Cache ($/1M)", "Speed", "Open-Wt"],
        "rows": t5_rows,
        "source": "Sources: Official provider API schedules [S11–S24], Artificial Analysis [S31], BNM [S43]. Blended = 75% In / 25% Out.",
    }

    # Table 6: Illustrative Monthly Workload Cost Scenarios (USD & MYR)
    sc_pivot = workloads[workloads["model_name"].isin([
        "Claude Opus 5.6", "GPT-6.3 Astra", "Claude Sonnet 5.6", "DeepSeek-V4 Pro", "Gemini 3 Flash", "DeepSeek-V4.1 Flash"
    ])]
    t6_rows = []
    for mname in ["Claude Opus 5.6", "GPT-6.3 Astra", "Claude Sonnet 5.6", "DeepSeek-V4 Pro", "Gemini 3 Flash", "DeepSeek-V4.1 Flash"]:
        sub = sc_pivot[sc_pivot["model_name"] == mname].set_index("scenario_key")
        def fmt(k):
            return f"${float(sub.loc[k, 'monthly_usd_standard']):,.2f} / RM {float(sub.loc[k, 'monthly_myr_standard']):,.0f}"
        t6_rows.append([mname, fmt("student"), fmt("developer"), fmt("coding_agent"), fmt("small_enterprise")])
    tables["T06_workload_scenarios"] = {
        "caption": "Table 6: Illustrative Monthly API Cost Scenarios (Standard Uncached, USD / MYR)",
        "headers": ["Model", "A: Student\n(1M/0.2M)", "B: Developer\n(10M/2M)", "C: Coding Agent\n(50M/10M)", "D: Enterprise\n(100M/20M)"],
        "rows": t6_rows,
        "source": f"Illustrative workloads calculated programmatically using verified Dec 2026 prices & BNM FX={fx} MYR/USD [S43].",
    }

    # Table 7: AI Accelerator Hardware Specifications
    t7_rows = []
    for _, r in hw.iterrows():
        t7_rows.append([
            r["accelerator"], r["vendor"], r["architecture"], str(r["release_year"]),
            str(r["fp8_tflops_dense"]), str(r["hbm_gb"]), str(r["bandwidth_tbs"]),
            str(r["tdp_watts"]), str(r["fp8_tflops_per_watt"]),
        ])
    tables["T07_hardware_specs"] = {
        "caption": "Table 7: Enterprise AI Accelerator Specifications (Dense Peak Values Without 2:4 Sparsity)",
        "headers": ["Accelerator", "Vendor", "Arch.", "Year", "FP8 TFLOPS", "HBM (GB)", "BW (TB/s)", "TDP (W)", "FP8/W"],
        "rows": t7_rows,
        "source": "Sources: NVIDIA [S37], AMD [S38], Google Cloud [S39]. N/D = Not disclosed. TDP is thermal rating, not measured load.",
    }

    # Table 8: Hypothetical 50 MW IT Data Centre Energy & CO2 Sensitivity Matrix
    t8_sub = energy_sens[energy_sens["utilisation_factor"].astype(float).isin([0.50, 0.75, 0.95])]
    t8_rows = []
    for _, r in t8_sub.iterrows():
        t8_rows.append([
            f"{float(r['utilisation_factor'])*100:.0f}%", f"{float(r['avg_it_power_mw']):.1f} MW",
            f"{float(r['pue']):.2f}", f"{float(r['avg_facility_power_mw']):.2f} MW",
            f"{float(r['annual_energy_mwh']):,.0f}", f"{float(r['annual_energy_gwh']):.1f}",
            f"{float(r['est_co2_kilotonnes']):.1f} kt",
        ])
    tables["T08_energy_sensitivity"] = {
        "caption": "Table 8: Hypothetical 50 MW IT-Load AI Data Centre Annual Energy & Emissions Sensitivity",
        "headers": ["Utilisation", "Avg IT Load", "PUE", "Avg Facility", "Annual MWh", "Annual GWh", "Est. CO₂e*"],
        "rows": t8_rows,
        "source": "Hypothetical engineering calculation (8,760 h/yr). *Illustrative grid intensity = 380 kg CO₂e/MWh.",
    }

    # Table 9: Regional AI Readiness & Malaysia Positioning
    t9_rows = regional[["region", "frontier_model_share_pct", "corporate_adoption_pct", "imf_readiness", "key_driver"]].values.tolist()
    for row in t9_rows:
        row[1] = f"{row[1]}%"
        row[2] = f"{row[2]}%"
    tables["T09_regional_comparison"] = {
        "caption": "Table 9: Regional AI Development, Corporate Adoption and Readiness Indicators (2026)",
        "headers": ["Region / Economy", "Est. Frontier Share", "Corp. Adoption", "IMF Readiness", "Primary Structural Driver"],
        "rows": t9_rows,
        "source": "Sources: Stanford AI Index [S28], IMF AI Preparedness Index [S42], Malaysia NAIO / Ministry of Digital [S44].",
    }

    # Table 10: 2027-2030 Alternative Development Scenarios
    t10_rows = [
        ["Conservative", "Pre-training data/energy limits bite; slower enterprise ROI", "780 TWh", "Gradual copilot integration", "Grid & regulatory delays"],
        ["Moderate (Base)", "Continued test-time RL scaling; IEA base DC growth (~15%/yr)", "945 TWh", "Mainstream coding & ops agents", "Inference cost vs. reasoning depth"],
        ["Accelerated", "Breakthrough algorithmic efficiency + autonomous R&D loops", "1,360 TWh", "Broad multi-agent enterprise workflows", "Safety verification & grid strain"],
    ]
    tables["T10_scenarios_2030"] = {
        "caption": "Table 10: Three Alternative AI Development Scenarios for 2027–2030 (Explicitly Forecasted)",
        "headers": ["Scenario", "Core Assumptions", "2030 DC Power", "Enterprise Capability", "Primary Risk / Uncertainty"],
        "rows": t10_rows,
        "source": "Author scenario synthesis grounded in IEA [S40], Epoch AI [S30] and OECD [S42]. Forecasts separated from observed data.",
    }

    # Table 11: Task-Based Model Recommendations (Chapter 12)
    t11_rows = [
        ["Engineering Students", "Gemini 3 Flash / DeepSeek-V4.1 Flash", "Phi-4 (14.7B) local", "Low cost (<RM 5/mo API), strong STEM & math"],
        ["Software Developers", "Claude Sonnet 5.6 / DeepSeek-V4 Pro", "Claude Opus 5.6 (hard bugs)", "Top SWE-bench & cost-efficient daily iteration"],
        ["Autonomous Coding Agents", "DeepSeek-V4 Pro / Claude Sonnet 5.6", "GPT-5.6 Sol + prompt caching", "96%+ SWE-bench with 60–90% cache savings"],
        ["Scientific Research", "GPT-6.3 Astra / Claude Fable 5.2", "Gemini 3.1 Pro (2M context)", "95–97% GPQA Diamond & 94% SimpleQA Verified"],
        ["Local / On-Premises", "Qwen3-235B-A22B / Llama 4 Scout", "Phi-4 14.7B / Mistral Small 4", "Apache 2.0 / MIT weights, full data sovereignty"],
        ["Enterprise RAG & Ops", "Claude Sonnet 5.6 / Mistral Large 3", "Cohere Command A / Nova Pro", "Long context, structured output, EU/regional compliance"],
    ]
    tables["T11_recommendations"] = {
        "caption": "Table 11: Evidence-Based AI Model Recommendations by User Profile (December 2026)",
        "headers": ["User Profile", "Primary Recommendation", "Alternative / Specialist", "Key Selection Rationale"],
        "rows": t11_rows,
        "source": "Synthesised from verified December 2026 benchmark, pricing and licensing datasets [S12–S36].",
    }

    out_path = PROC_DIR / "report_tables.json"
    out_path.write_text(json.dumps(tables, indent=2), encoding="utf-8")
    print(f"[generate_tables] Generated {len(tables)} formatted report tables at {out_path}")


if __name__ == "__main__":
    build_tables()
