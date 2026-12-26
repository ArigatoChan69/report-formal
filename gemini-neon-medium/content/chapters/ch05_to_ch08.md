# Chapter 5 — Benchmark Methodology

## 5.1 Benchmark Selection

Reliable evaluation of foundation models requires multi-dimensional suites spanning knowledge, scientific reasoning, mathematics, software engineering, multimodal perception, long-context retrieval, computer use, factual calibration and human preference [29]. Legacy static benchmarks such as MMLU and GSM8K have largely reached ceiling performance and no longer discriminate meaningfully among 2026 frontier models [28]. Accordingly, this study tracks 15 benchmark suites across eight capability categories plus two independent holistic platforms (LMArena and Artificial Analysis) [31]–[36], explicitly flagging saturation status in Table 2.

[[TABLE:T02_benchmark_suites]]

## 5.2 Evaluation Protocols

A benchmark score is meaningless without its execution protocol. Every entry in `data/benchmarks.csv` records the exact model identifier, benchmark version, evaluation date, metric definition, scoring direction, reasoning effort tier, tool availability (e.g. Python interpreter or bash shell), agent scaffold, pass@k sampling setting and evaluator identity.

## 5.3 Data Normalisation

Percentage-based benchmarks share a natural [0, 100] scale, whereas Bradley-Terry Elo ratings (LMArena) and composite indices (Artificial Analysis v5.1) operate on distinct numerical scales [31], [32]. Rather than artificially rescaling Elo into percentages, this report preserves native units on every leaderboard and chart. Where the optional editorial composite index is constructed in Chapter 6, only verified percentage-based benchmarks under compatible tool-free or standardised protocols are aggregated, without imputing missing values as zero.

## 5.4 Comparability Criteria

Four strict non-comparability rules govern all tables and figures: (1) different benchmark versions (e.g. SWE-bench Verified standard 2024–2025 scaffolds versus the 2026 standardised Mini-SWE-agent bash-only harness) are presented in separate panels [33]; (2) tool-assisted mathematics scores (e.g. OpenAI o4-mini's 99.5% on AIME 2025 with Python execution [11]) are colour-coded and excluded from tool-free rankings; (3) pass@1 scores are never merged with pass@k majority-voting scores; and (4) different reasoning effort configurations (`low`, `medium`, `high`, `max`) are documented explicitly.

## 5.5 Independent Versus Developer-Reported Results

Developer-reported launch benchmarks frequently employ bespoke system prompts, custom retry scaffolds or unverified test-time compute budgets. Independent evaluation bodies—including Epoch AI, Artificial Analysis, Princeton's SWE-bench team, CAIS/Scale AI, ARC Prize, Stanford HELM and LMArena—provide standardised, audited baselines [29]–[36]. Every observation in the database distinguishes `Independently measured` from `Developer-reported` evidence.

## 5.6 Statistical Limitations

Small benchmark sample sizes introduce substantial binomial confidence intervals. For instance, AIME consists of 30 problems per annual examination, meaning a single question shifts accuracy by 3.33 percentage points—making differences of 1–3 percentage points statistically indistinguishable. Similarly, 500-problem suites such as SWE-bench Verified carry roughly ±2–3 percentage point margins at 95% confidence, cautioning against over-interpreting narrow leaderboard gaps.

## 5.7 Benchmark Contamination

Because pre-training corpora ingest vast snapshots of the public internet, static public benchmarks risk inadvertent training-set contamination. Models may memorise problem templates or GitHub pull requests rather than demonstrating genuine generalisation. This risk has accelerated the community transition toward private held-out test sets (ARC-AGI-2, FrontierMath) [30], [34] and dynamically updated rolling evaluations such as SWE-bench-Live [33].

## 5.8 Reliability and Reproducibility

Non-deterministic sampling temperatures, silent provider API checkpoint updates and undocumented routing changes undermine longitudinal reproducibility. Recording exact dated model identifiers (e.g. `claude-3-7-sonnet-20250224`, `gpt-4.1-2025-04-14`, `deepseek-v4-pro-0813`) and freezing the verified research snapshot in `data/raw/` ensures full auditability of every figure in this report.

---

# Chapter 6 — Comparative AI Performance

## 6.1 General Intelligence

Between 2020 and 2026, frontier performance progressed rapidly across general knowledge and reasoning evaluations, driving successive benchmark retirements (Figure 6). MMLU climbed from 43.9% (GPT-3, 2020) to 86.4% (GPT-4, 2023) and surpassed 91%–93% by 2025–2026 [4], [7], [28]. To measure remaining headroom, researchers introduced **Humanity's Last Exam (HLE)**—2,500+ expert-vetted multimodal questions [35]—and **ARC-AGI-2**, which tests fluid abstract rule induction from few visual grid examples [34]. On full multimodal HLE, verified public leaders reach 54.8% (GPT-6.3 Astra), 53.8% (Claude Fable 5.2; 74.3% on the text-only HLE-Diamond subset) and 46.5% (Gemini 3.1 Pro), confirming substantial unresolved difficulty (Figure 8A). On ARC-AGI-2, performance jumped from 4.9% (Gemini 2.5 Pro, June 2025) to 31.1% (Gemini 3 Pro, November 2025) and 95.8% under high-effort GPT-6.3 Astra configurations in late 2026 (Figure 8B) [16], [34].

[[FIGURE:fig06_historical_benchmarks|Figure 6: Historical Frontier Benchmark Progression and Saturation Trajectory (2020–2026) across MMLU, GPQA Diamond and SWE-bench Verified [7], [16], [28], [33].]]

[[FIGURE:fig08_reasoning_hle_arc|Figure 8: General and Abstract Reasoning — Humanity's Last Exam (Full Multimodal, Panel A) and ARC-AGI-2 Public Evaluation (Panel B) [16], [34], [35].]]

## 6.2 Scientific Reasoning

GPQA Diamond evaluates PhD-level biology, physics and chemistry problems designed to resist straightforward search. Whereas GPT-4o scored 53.6% in 2024 and DeepSeek-R1 reached 71.5% in January 2025, extended reasoning pushed Claude 3.7 Sonnet to 84.8% (February 2025), Gemini 3 Flash to 90.4% (December 2025), Gemini 3.1 Pro to 95.4% (March 2026) and GPT-6.3 Astra to 97.0% (November 2026) [8], [12], [13], [16], [18]. Figure 7 illustrates this rapid progression toward benchmark saturation.

[[FIGURE:fig07_gpqa_diamond|Figure 7: Scientific Reasoning — GPQA Diamond Accuracy (%, Tool-Free pass@1) Across Proprietary and Open-Weight Models [8], [12], [13], [16], [18], [20], [23].]]

## 6.3 Mathematical Problem Solving

Competition mathematics underwent complete saturation at the high-school Olympiad tier between late 2024 and 2026 (Figure 9). On AIME 2024, OpenAI o1 (79.2%) and open-weight DeepSeek-R1 (79.8%, alongside 97.3% on MATH-500) established the RL reasoning paradigm [9], [18]. On AIME 2025, OpenAI o4-mini achieved 99.5% with Python code execution [11], while GPT-5.6 Sol, Grok 4.6 and open-weight Kimi K2 Thinking reached 100.0% [12], [23], [27]. Research-level mathematics evaluation has therefore shifted to Epoch AI's **FrontierMath**, where blind held-out problems continue to differentiate frontier reasoning systems [30].

[[FIGURE:fig09_mathematics_benchmarks|Figure 9: Competition Mathematics Benchmarks (AIME 2024/2025 and MATH-500), Separating Tool-Free and Python-Assisted Protocols [9], [11], [12], [18], [23], [27].]]

## 6.4 Programming and 6.5 Software Engineering

Real-world software engineering—fixing bugs across multi-file repositories with passing unit tests—is tracked primarily through **SWE-bench Verified** (500 human-filtered GitHub issues) [33]. Under 2024–2025 standard scaffolds (Figure 10A), resolution rates climbed from 49.0% (Claude 3.5 Sonnet) and 54.6% (GPT-4.1) to 76.2%–78.0% (Claude Sonnet 4.5, Gemini 3 Pro and Gemini 3 Flash) [10], [15], [16], [33]. In 2026, standardised bash-only **Mini-SWE-agent** evaluations (Figure 10B) saw Claude Opus 5.6 (97.0%), open-weight DeepSeek-V4 Pro (96.4%), GPT-5.6 Sol (96.2%) and Grok 4.6 (95.6%) approach complete ceiling saturation, motivating the field's migration to continuously refreshed **SWE-bench-Live** benchmarks [33].

[[FIGURE:fig10_swebench_verified|Figure 10: Software Engineering — SWE-bench Verified Resolution Rates Separated by Standard 2024–2025 Scaffolds (Panel A) and 2026 Mini-SWE-agent Harness (Panel B) [10], [13], [16], [33].]]

## 6.6 Multimodal Understanding

On **MMMU-Pro** (10-option college-level vision-heavy questions engineered to prevent text-only guessing), GPT-5.6 Sol leads at 85.8%, followed closely by Moonshot's Kimi K3.1 Pro (84.1%) and Google's Gemini 3.1 Pro (83.9%) (Figure 11A) [12], [16], [27]. In long-form video comprehension, GPT-4.1 demonstrated 72.0% on Video-MME (no subtitles) [10], while Gemini 3 Pro/3.1 Pro extend native multi-hour video processing across 1M–2M token contexts [16].

## 6.7 Long-Context Performance

Advertised context windows (128K to 10M tokens) do not guarantee uniform retrieval accuracy across all positions. On the **RULER** 128K multi-hop retrieval and aggregation suite, verified 2026 leaders maintain 91%–95.2% retention: Gemini 3.1 Pro (95.2%), Claude Opus 5.6 (94.1%), GPT-5.6 Sol (93.8%) and open-weight Qwen3-235B-A22B (91.0%) [12], [14], [16], [21].

## 6.8 Computer Use and 6.9 Agentic Performance

Autonomous execution across live desktop operating systems, browsers and terminal applications is measured by **OSWorld-Verified** [36]. By late 2026, general foundation models configured for computer use—led by Claude Fable 5.2 (82.8%) and Claude Opus 5.6 (81.8%)—surpassed the benchmark's early human baseline of ~72% (Figure 11B), while specialised agent harnesses reached up to 90.1% [36]. Nevertheless, multi-hour unsupervised workflows remain vulnerable to compounding step errors and UI state drift.

[[FIGURE:fig11_multimodal_agentic|Figure 11: Multimodal Understanding (MMMU-Pro, Panel A) and Autonomous Computer Use (OSWorld-Verified vs. 72% Early Human Baseline, Panel B) [12], [16], [27], [36].]]

## 6.10 Factual Reliability and 6.11 Human Preference

Factual calibration without web retrieval is audited by Epoch AI's **SimpleQA Verified** (Figure 12A), where Claude Fable 5.2 leads at 94.0%, followed by Claude Opus 5.6 (89.1%) and GPT-6.3 Astra (78.9%) [30]. On **LMArena Chatbot Arena** (blind crowdsourced Bradley-Terry Elo, Figure 12B), Anthropic's Claude Opus 5.6 (1,535 Elo), OpenAI's GPT-6.3 Astra (1,528 Elo) and Google's Gemini 3.1 Pro (1,512 Elo) occupy the elite 1,500+ tier, while open-weight DeepSeek-V4 Pro (1,462 Elo) and xAI's Grok 4.6 (1,448 Elo) anchor the strong frontier-adjacent bracket [32].

[[FIGURE:fig12_reliability_lmarena|Figure 12: Factual Reliability on SimpleQA Verified (Panel A) and Crowdsourced Human Preference Elo on LMArena (Panel B) [30], [32].]]

## 6.12 Overall Comparative Findings

No single model dominates every evaluation domain. Table 3 presents protocol-separated category leaders, Figure 13 displays the multi-domain performance matrix with unverified cells masked explicitly as `N/V`, and Table 4 reports the optional editorial composite index alongside coverage percentages and sensitivity checks across equal-weight and coding-heavy weighting schemes. Because rank positions shift under alternative weightings and coverage varies from 35% to 70%, category-specific leaderboards remain the authoritative basis for model selection.

[[TABLE:T03_category_leaders]]

[[FIGURE:fig13_performance_heatmap|Figure 13: Frontier AI Model Multi-Domain Performance Matrix. Missing evaluations are masked explicitly as N/V and never imputed as zero [12]–[36].]]

[[TABLE:T04_composite_sensitivity]]

---

# Chapter 7 — AI Economics and Cost Efficiency

## 7.1 Historical API Pricing

Token inference pricing has experienced one of the steepest deflationary curves in modern computing history. When OpenAI launched GPT-4 (8K context) in March 2023, developers paid $30.00 per million input tokens and $60.00 per million output tokens [7]. Within twenty months, GPT-4 Turbo ($10.00/$30.00) and GPT-4o ($5.00/$15.00 in May 2024; cut to $2.50/$10.00 in October 2024) reduced flagship input costs by 91.7% [7], [8]. In January 2025, DeepSeek-R1 introduced reasoning-class API inference at $0.55/$2.19 [18], and by August 2025 GPT-5 debuted at $1.25/$10.00 [12]—a 95.8% reduction from GPT-4's 2023 input rate. Stanford HAI documents an aggregate >280-fold price collapse for GPT-3.5-equivalent performance over the multi-year cycle [28] (Figure 15).

[[FIGURE:fig15_historical_price_collapse|Figure 15: Frontier and High-Efficiency API Token Price Trajectory (2023–2026, Logarithmic Scale), Illustrating >90% Flagship Price Compression [7]–[19], [28].]]

## 7.2 Current API Pricing

By December 2026, commercial API pricing stratifies cleanly into three economic tiers (Figure 14 and Table 5): (a) **Ultra-efficient Flash/Mini/SLM tiers** ($0.07–$0.35 input / $0.14–$2.50 output), including Phi-4 hosted, Claude Haiku 5.5, Mistral Small 4, DeepSeek-V4.1 Flash and Gemini 3 Flash [14], [16], [19], [22], [24]; (b) **Production workhorse tiers** ($0.50–$2.00 input / $1.50–$12.00 output), led by Mistral Large 3, DeepSeek-V4 Pro, GPT-5, Qwen3.8-Max, Grok 4.6, Claude Sonnet 5.6 and Gemini 3 Pro [12], [14], [16], [19], [21]–[23]; and (c) **Premium frontier reasoning tiers** ($2.50–$4.00 input / $12.00–$20.00 output), anchored by GPT-6.3 Astra and Claude Opus 5.6 [12], [14]. All Malaysian ringgit (MYR) equivalents in Table 5 and throughout this report are calculated using the verified **Bank Negara Malaysia (BNM) official reference rate of 4.1515 MYR per 1 USD on 24 December 2026** [43].

[[FIGURE:fig14_api_pricing|Figure 14: Current Commercial and Hosted Open-Weight API Pricing (USD per 1 Million Tokens, Log Scale, December 2026) [8]–[26].]]

[[TABLE:T05_api_pricing]]

## 7.3 Input and Output Token Economics

Across nearly all API providers, output tokens are priced 3× to 8× higher than input tokens because autoregressive decode is memory-bandwidth-bound while prompt prefill is compute-parallelised. Two modifiers materially alter effective spend: **Prompt Caching** reduces repeated input context costs by 50% to 90% (e.g. Claude Sonnet 5.6 drops from $2.00 to $0.20/1M cached input; DeepSeek-V4 Pro drops by up to 90%) [14], [19], while **Batch APIs** discount asynchronous 24-hour workloads by 50% [12], [14]. Conversely, **reasoning models** bill hidden internal chain-of-thought tokens at the output token rate, meaning a high-effort query that emits 500 visible tokens after 4,500 thinking tokens incurs 5,000 output tokens of billing [9], [12].

## 7.4 Subscription Versus API Access

Consumer subscriptions (typically $20/month, ~RM 83/month, or $100–$200/month pro tiers) bundle web interfaces, search and fixed rate limits, making them economical for individual knowledge workers with unpredictable bursts of usage. Programmatic APIs scale linearly with exact token consumption, provide zero-data-retention enterprise terms, support automated software pipelines and frequently cost under $5/month (RM 21) for moderate individual developers using Flash or open-weight endpoints.

## 7.5 Inference Efficiency and 7.6 Cost Per Completed Task

Per-token price alone cannot determine economic optimality: a cheaper model that requires three retries to resolve a software bug may cost more per completed task than a more capable model succeeding on the first attempt. Figure 16 pairs verified December 2026 blended API pricing (75% input / 25% output) against Artificial Analysis Intelligence Index v5.1 [31], isolating the **Cost–Performance Pareto Frontier**: DeepSeek-V4.1 Flash, Gemini 3 Flash, DeepSeek-V4 Pro, Claude Sonnet 5.6, GPT-6.3 Astra and Claude Opus 5.6. Figure 17 maps generation speed (tokens/second) against intelligence, illustrating the trade-off between high-throughput Flash models (210–290 t/s) and deep reasoning flagships (68–96 t/s) [31].

[[FIGURE:fig16_pareto_frontier|Figure 16: Intelligence vs. Blended Inference Cost — Cost–Performance Pareto Frontier (Artificial Analysis v5.1 vs. Dec 2026 Blended USD/1M) [12]–[23], [31].]]

[[FIGURE:fig17_speed_vs_capability|Figure 17: Inference Output Throughput (Tokens/Second) vs. Artificial Analysis Intelligence Index v5.1 Across Frontier Endpoints [31].]]

## 7.7 Cost–Performance Trade-Offs and 7.8 Hosting Open-Weight Models

Self-hosting open-weight models (such as Qwen3-235B-A22B, Llama 4 Maverick or DeepSeek-V4 Pro) eliminates per-token API fees but introduces fixed GPU capital or cloud rental expenditure, engineering DevOps overhead and low-utilisation idle costs. For workloads below ~200 million tokens/month, serverless API endpoints are almost universally cheaper than dedicated 8×H100/H200 clusters; self-hosting becomes economically compelling primarily at sustained high utilisation (>60% load) or where strict regulatory data residency prohibits external API transit.

## 7.9 Enterprise Adoption Costs and 7.10 Affordability for Individual Users

Table 6 quantifies four illustrative monthly workload scenarios programmatically in both USD and MYR (BNM 4.1515 MYR/USD, 24 December 2026 [43]), while Figure 18 demonstrates the substantial savings achieved by 60% prompt caching in Scenario C (Autonomous Coding Agent: 50M input / 10M output tokens/month). For a Malaysian university student (Scenario A: 1M input / 0.2M output tokens/month), frontier-grade assistance costs just $0.36 (RM 1.50/month) on DeepSeek-V4.1 Flash or $0.85 (RM 3.53/month) on Gemini 3 Flash—making high-capability AI broadly affordable across emerging economies.

[[TABLE:T06_workload_scenarios]]

[[FIGURE:fig18_workload_costs|Figure 18: Illustrative Scenario C (Autonomous Coding Agent: 50M Input / 10M Output Tokens/Month) Comparing Standard Uncached vs. 60% Cached Monthly API Spend in USD and MYR [12]–[19], [43].]]

---

# Chapter 8 — Computing Infrastructure and Energy

## 8.1 AI Data Centre Infrastructure

Modern frontier AI clusters are purpose-built high-density factories. Whereas traditional enterprise colocation racks draw 5–15 kW, liquid-cooled AI racks such as NVIDIA's GB200 NVL72 draw 100–130 kW per cabinet [37], requiring direct-to-chip liquid cooling, high-voltage 132 kV–275 kV substation interconnects and optical InfiniBand or Ethernet fabrics capable of terabit-scale all-to-all gradient synchronisation.

## 8.2 CPU, GPU and Accelerator Architectures and 8.3 Memory Bandwidth

General-purpose CPUs optimise single-thread branching latency, whereas AI accelerators maximise dense matrix-multiply-accumulate (GEMM) throughput across thousands of tensor cores operating in BF16, FP8 and FP4 precisions. Because autoregressive token decoding loads billions of weights per token, **High Bandwidth Memory (HBM3/HBM3e) capacity and memory bandwidth** frequently bound real-world inference speed more tightly than raw FLOPs.

## 8.4 Training Versus Inference

Pre-training demands tightly coupled multi-thousand-GPU clusters with high-speed interconnects running continuously for weeks or months at high utilisation (>80%). Inference, by contrast, is geographically distributed closer to end users, exhibits diurnal load cycles and prioritises latency (TTFT), throughput per watt and cost per million tokens.

## 8.5 NVIDIA, 8.6 AMD, 8.7 Google TPU and 8.8 Other AI Accelerators

Figure 19 and Table 7 compare ten verified enterprise accelerators using **dense peak specifications** (excluding structured 2:4 sparsity marketing multipliers). NVIDIA's Blackwell B200 (4,500 FP8 TFLOPS, 192 GB HBM3e, 8.0 TB/s, 1,000 W TDP) more than doubles Hopper H100's dense FP8 compute (1,979 TFLOPS, 80 GB, 3.35 TB/s, 700 W) [37]. AMD's Instinct CDNA 4 MI355X delivers 5,033 dense FP8 TFLOPS and 288 GB HBM3e at 8.0 TB/s and 1,400 W Total Board Power [38]. Google's custom Cloud TPU lineage scaled from TPU v5p (459 BF16 TFLOPS, 95 GiB, ~450 W) and Trillium v6e (918 BF16 TFLOPS) to liquid-cooled **Ironwood** (4,614 FP8 TFLOPS, 192 GB HBM3e, 7.37 TB/s) [39]. Custom hyperscaler ASICs—including AWS Trainium/Inferentia and Meta MTIA—further diversify inference supply chains.

[[FIGURE:fig19_hardware_comparison|Figure 19: Enterprise AI Accelerator Specifications — Peak Dense FP8 Compute (Panel A) and HBM Capacity & Bandwidth (Panel B) Across NVIDIA, AMD and Google TPU [37]–[39].]]

[[TABLE:T07_hardware_specs]]

## 8.9 Electrical Power Consumption: Power Versus Energy Units

Rigorous engineering analysis requires distinguishing instantaneous **power** (rate of energy transfer) from cumulative **energy** (work performed over time):

- **Power units**: Watt (W = 1 J/s), Kilowatt (1 kW = 10³ W; typical household appliance), Megawatt (1 MW = 10⁶ W; ~1,000 high-power AI GPUs at peak), Gigawatt (1 GW = 10⁹ W; a utility-scale nuclear or combined-cycle gas power plant).
- **Energy units**: Kilowatt-hour (kWh = 1 kW sustained for 1 hour), Megawatt-hour (1 MWh = 10³ kWh), Terawatt-hour (1 TWh = 10⁹ kWh; national grid scale).

Hardware Thermal Design Power (TDP, e.g. 1,000 W for B200) is a maximum thermal ceiling, not measured average electricity consumption; real clusters operate below peak TDP due to communication stalls, batching variation and diurnal demand.

## 8.10 Cooling Systems and 8.11 Data Centre Energy Efficiency

Facility electrical efficiency is measured by **Power Usage Effectiveness (PUE)**:

`PUE = Total Facility Energy / IT Equipment Energy`

An ideal theoretical PUE is 1.00 (zero overhead). Legacy air-cooled data centres often operate at PUE 1.45–1.60, whereas modern hyperscale direct-to-chip liquid-cooled AI facilities achieve PUE 1.10–1.25. Annual facility electricity consumption is calculated as:

`Annual Energy Consumption (MWh) = Average Facility Power (MW) × 8,760 hours/year`

Figure 20 illustrates power flow for a **hypothetical 50 MW rated IT-load AI data centre** operating at 75% average utilisation (37.50 MW average IT load) and PUE 1.25 (46.88 MW average facility power), yielding **410,625 MWh/year (410.6 GWh)**. Table 8 and Figure 21B present the full sensitivity matrix across utilisation (50%–95%) and PUE (1.10–1.55), demonstrating that improving PUE from 1.55 to 1.10 at 75% utilisation saves **147,825 MWh/year**—equivalent to ~56.2 kilotonnes of CO₂e annually at an illustrative grid carbon intensity of 380 kg CO₂e/MWh.

[[FIGURE:fig20_datacentre_power_flow|Figure 20: AI Data Centre Electrical Power Flow and PUE Accounting for a Hypothetical 50 MW IT-Load Facility (75% Utilisation, PUE 1.25) [40].]]

[[TABLE:T08_energy_sensitivity]]

## 8.12 Renewable Energy Integration and 8.13 Environmental Implications

According to the International Energy Agency's *Energy and AI* special report, global data centre electricity consumption reached approximately **415 TWh in 2024** (~1.5% of global electricity demand) and is projected in the IEA base case to more than double to **945 TWh by 2030** (~14.7% CAGR; nearly 3% of global demand, comparable to Japan's entire annual electricity consumption), with AI-accelerated servers expanding at ~30% per year [40] (Figure 21A). While individual accelerator energy efficiency improves by roughly 40% per year [28], aggregate electricity demand continues rising via Jevons-style expansion in cluster scale and test-time compute. Mitigating grid strain and potable water consumption (particularly in tropical hubs such as Johor, Malaysia) requires closed-loop liquid cooling, utility-scale solar plus battery storage, nuclear power purchase agreements and strict renewable-energy mandates [40], [44].

[[FIGURE:fig21_energy_demand_sensitivity|Figure 21: Global Data Centre Electricity Demand (IEA Observed & Base-Case Projection, Panel A) and Hypothetical 50 MW Facility PUE Sensitivity (Panel B) [40].]]
