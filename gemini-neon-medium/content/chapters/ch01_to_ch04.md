# Chapter 1 — Introduction

## 1.1 Background

Artificial intelligence has matured from a specialised subfield of computer science into foundational general-purpose computational infrastructure. Following the publication of the Transformer architecture in June 2017 [1], sustained scaling of model parameters, training corpora, post-training alignment and specialised silicon transformed language and multimodal modelling across scientific research, software engineering, industrial operations and public policy [4], [5], [28]. By late 2026, frontier systems routinely operate over context windows of 256,000 to 2,000,000 tokens, execute multi-step computer-use workflows, invoke external tools autonomously and generate verifiable mathematical and software solutions [12], [14], [16], [36].

Yet the public discourse surrounding artificial intelligence frequently conflates marketing announcements with independently audited evidence. Benchmark scores are routinely compared across incompatible scaffolds, undisclosed parameter counts are speculated upon without verification, token sticker prices are quoted without accounting for hidden reasoning overhead, and theoretical chip thermal ratings are mistaken for measured grid electricity consumption. A rigorous, reproducible and transparently sourced engineering synthesis is therefore necessary for technical professionals, researchers, students and institutional decision-makers.

## 1.2 Research Objectives

This publication provides an objective, evidence-based technical assessment of global artificial intelligence progress from 2017 through 26 December 2026. Specifically, it aims to: (a) document the historical and architectural evolution of modern foundation models; (b) compare proprietary and open-weight systems across protocol-separated benchmarks; (c) quantify API inference economics in both US dollars (USD) and Malaysian ringgit (MYR); (d) analyse enterprise AI accelerator hardware, data centre power engineering and environmental implications; (e) examine industrial adoption globally and within Southeast Asia and Malaysia; and (f) establish transparent, scenario-based projections for 2027–2030.

## 1.3 Research Questions

The investigation addresses ten core research questions:

1. How has artificial intelligence progressed quantitatively and architecturally since 2017?
2. Which technical breakthroughs contributed most decisively to modern frontier capabilities?
3. Which AI models demonstrate the strongest independently measured performance across distinct capability domains?
4. How do proprietary frontier models and open-weight models compare in capability, licensing and total cost?
5. How have intelligence, API inference cost, generation throughput and data centre energy requirements evolved over time?
6. Which systems are best suited to software engineering, mathematics, scientific reasoning, research, multimodal tasks and everyday productivity?
7. How reliable are widely cited AI benchmarks given saturation, scaffold dependence and potential contamination?
8. What are the measurable economic and industrial consequences of enterprise AI deployment, including in Malaysia and Southeast Asia?
9. Which technical, economic, environmental and governance limitations remain unresolved as of December 2026?
10. What trajectories for capabilities and energy demand are plausible between 2027 and 2030 under conservative, moderate and accelerated assumptions?

## 1.4 Scope of Study

The empirical scope spans June 2017 to 26 December 2026. No releases, benchmark entries or regulatory events beyond the verified cut-off date are included. Model coverage encompasses 42 individually identifiable versions from 13 organisations: OpenAI, Anthropic, Google DeepMind, DeepSeek, Meta, Alibaba Qwen, Mistral AI, xAI, Moonshot AI, Microsoft, Amazon, Cohere and historical Google Brain baselines [1]–[27]. Consumer subscription products are separated strictly from foundation model API identifiers.

## 1.5 Research Methodology

Primary technical reports, peer-reviewed conference papers, official provider pricing schedules, hardware datasheets, central bank exchange-rate tables and independent benchmark consortia form the evidentiary backbone of this study [28]–[45]. Every quantitative observation is stored in structured CSV datasets, linked to a unique source identifier (`S01`–`S45`) in `research/sources.csv`, and classified explicitly as independently measured, developer-reported, third-party estimate, calculated value or scenario forecast. All derived financial, statistical and energy calculations are executed programmatically in Python with deterministic verification.

## 1.6 Data Collection

Data collection prioritised cross-verification across Stanford HAI AI Index [28], Stanford HELM [29], Epoch AI [30], Artificial Analysis [31], LMArena [32], SWE-bench [33], ARC Prize [34], CAIS/Scale AI [35], XLang Lab OSWorld [36], IEA [40], McKinsey [41], OECD/IMF [42], Bank Negara Malaysia [43], Malaysia's National AI Office [44] and EU/NIST regulatory registries [45]. Missing values are never imputed as zero; they are coded strictly as `N/A` (not applicable), `N/D` (not disclosed) or `N/V` (not independently verified).

## 1.7 Research Limitations

Five structural constraints qualify the findings: (1) proprietary labs rarely disclose parameter counts or training compute (`N/D`); (2) static benchmarks face rapid saturation and contamination risk; (3) reasoning models bill internal thinking tokens at output rates, making per-task cost dependent on reasoning depth; (4) sparse evaluation overlap prevents universal single-score ranking without coverage disclosure; and (5) hardware TDP figures denote thermal design ceilings rather than measured facility power draw.

---

# Chapter 2 — The Evolution of Artificial Intelligence

## 2.1 Early Artificial Intelligence

Modern artificial intelligence rests on seven decades of theoretical foundations, beginning with formal models of computation, early symbolic logic programmes and rule-based expert systems developed between the 1950s and 1980s. Symbolic systems encoded domain knowledge explicitly through hand-crafted heuristics and logical inference engines. While effective in constrained formal domains, symbolic architectures struggled with perceptual ambiguity, noisy real-world inputs and the combinatorial cost of manual rule maintenance.

## 2.2 Development of Machine Learning

During the 1990s and 2000s, statistical machine learning replaced hand-coded rules with algorithms that inferred decision boundaries directly from labelled datasets. Support vector machines, random forests, gradient-boosted decision trees and probabilistic graphical models delivered reliable industrial performance in fraud detection, credit scoring and industrial telemetry. However, classical machine learning depended heavily on manual feature engineering, limiting generalisation across unstructured text, audio and visual data.

## 2.3 Emergence of Deep Learning

The resurgence of multi-layer artificial neural networks—accelerated by graphics processing units (GPUs), large labelled corpora such as ImageNet and stable optimisation techniques—eliminated much of the manual feature-engineering bottleneck. Convolutional neural networks (CNNs) transformed computer vision, while recurrent neural networks (RNNs) and long short-term memory (LSTM) architectures advanced sequential speech and text modelling. Nevertheless, sequential recurrence prevented efficient parallelisation across long sequences and suffered from vanishing gradients over extended context windows.

## 2.4 The Transformer Breakthrough

In June 2017, Vaswani et al. introduced the Transformer architecture, replacing recurrence entirely with scaled dot-product self-attention and positional encodings [1]. Self-attention enabled every token in a sequence to attend directly to every other token in parallel, unlocking massive hardware utilisation on GPU and TPU clusters. Within sixteen months, Devlin et al. demonstrated bidirectional masked pre-training with BERT (October 2018) [2], while OpenAI pursued autoregressive decoder-only scaling with GPT-2 (1.5 billion parameters, February 2019), establishing zero-shot multitask transfer without task-specific fine-tuning [3].

## 2.5 Large Language Models

In May 2020, OpenAI's GPT-3 (175 billion parameters) demonstrated that scaling autoregressive Transformers yielded emergent in-context few-shot learning [4]. Two years later, DeepMind's Chinchilla study (March 2022) revised compute-optimal scaling laws, proving that earlier models were substantially undertrained relative to their parameter counts and establishing a roughly 20:1 ratio of training tokens to parameters for compute-optimal pre-training [5]. Simultaneously, Ouyang et al. formalised reinforcement learning from human feedback (RLHF) via InstructGPT (March 2022), aligning pre-trained models with human instruction-following intent [6]. The public launch of ChatGPT in November 2022 translated these research advances into mass global adoption.

## 2.6 Generative Artificial Intelligence

Between 2023 and 2024, generative AI expanded beyond conversational text into high-resolution image synthesis, code generation, audio transcription and enterprise knowledge retrieval. OpenAI's GPT-4 (March 2023) established a new capability baseline—reaching 86.4% on 5-shot MMLU—while Anthropic's Claude 2 and Claude 3 series and Meta's open-weight Llama models catalysed intense multi-developer competition [7], [13], [20].

## 2.7 Multimodal Systems

Native multimodality matured rapidly in 2024. Rather than chaining separate optical character recognition, speech-to-text and language modules, models such as Google DeepMind's Gemini 1.5 Pro (February 2024, 2 million-token context window) and OpenAI's GPT-4o (May 2024) processed text, images, audio and video within unified neural representations [8], [15]. By 2025–2026, native multimodal comprehension became standard across flagship releases including Gemini 3 Pro, GPT-6.3 Astra and Grok 4.6 [12], [16], [23].

## 2.8 Reasoning Models

A decisive architectural pivot occurred in September 2024 with OpenAI's o1 series, which applied large-scale reinforcement learning directly to chain-of-thought reasoning [9]. Instead of emitting answers in a single forward pass, reasoning models allocate variable test-time compute to decompose problems, verify intermediate steps and backtrack from errors. In January 2025, DeepSeek-R1 replicated and openly published this RL reasoning paradigm under an MIT licence, achieving 79.8% on AIME 2024 and 97.3% on MATH-500 [18]. Anthropic's Claude 3.7 Sonnet (February 2025) subsequently unified fast standard generation and extended thinking within a single hybrid model [13], a pattern adopted across GPT-5 (August 2025), Gemini 3 (November 2025) and 2026 frontier releases [12], [14], [16].

## 2.9 Autonomous AI Agents

During 2025 and 2026, frontier models evolved from stateless chat interfaces into autonomous software and computer-use agents. Paired with bash terminals, browser automation, Model Context Protocol (MCP) integrations and persistent state management, models such as Claude Opus 5.6, Claude Fable 5.2, GPT-5.6 Sol, DeepSeek-V4 Pro and Kimi K2 Thinking execute multi-hundred-step tool chains, resolve real GitHub issues and navigate desktop operating systems [14], [19], [27], [33], [36].

## 2.10 Major Developments Between 2017 and 2026

Epoch AI's historical tracking confirms that training compute for frontier models expanded at roughly 5× per year from 2020 onward (doubling approximately every 5.2 months), crossing 10²⁶ FLOPs in 2025 and exceeding 10²⁷ FLOPs in 2026 [30]. Figure 1 illustrates this ten-year progression from the 2017 Transformer to late-2026 agentic reasoning systems.

[[FIGURE:fig01_milestones_compute|Figure 1: Frontier AI Milestones and Estimated Training Compute Trajectory (2017–2026). Training compute plotted on a logarithmic scale (log10 FLOPs) alongside landmark releases [1]–[5], [7], [30].]]

---

# Chapter 3 — How Modern AI Works

## 3.1 Neural Networks

At their mathematical core, modern AI models are deeply layered parameterised functions mapping numerical input tensors to output probability distributions. Each layer applies learned affine transformations (matrix multiplications with weight matrices *W* and bias vectors *b*) interleaved with non-linear activation functions such as SwiGLU. Training adjusts billions or trillions of floating-point weights via stochastic gradient descent (typically AdamW) using backpropagation to minimise a differentiable loss objective.

## 3.2 Tokenisation

Text and multimodal inputs are converted into discrete integer sequences prior to neural processing. Modern large language models employ subword tokenisation algorithms—predominantly Byte-Pair Encoding (BPE) or Unigram language models—with vocabularies ranging from 100,000 to over 250,000 tokens. In English prose, one token averages approximately 0.75 words (roughly four characters), whereas source code, non-Latin scripts and structured JSON exhibit distinct token-to-character ratios that directly influence context consumption and API billing.

## 3.3 Embeddings

Each discrete token ID indexes into a learned embedding matrix, projecting symbols into dense continuous vectors of dimension *d*model (commonly 4,096 to 16,384 in large models). Semantic, syntactic and relational similarities are encoded as geometric relationships within this vector space. Because self-attention is inherently permutation-invariant, modern Transformers inject sequence order using Rotary Position Embeddings (RoPE), which rotate query and key vectors in complex planes to preserve relative token distances across context windows exceeding one million tokens.

## 3.4 Attention Mechanisms

Scaled dot-product self-attention computes dynamic contextual weightings across all preceding tokens in an autoregressive sequence:

`Attention(Q, K, V) = softmax((Q · K^T) / sqrt(d_k) + M) · V`

where *Q*, *K* and *V* denote learned linear projections of the input activations into Query, Key and Value subspaces, *d*k is the head dimension preventing softmax saturation, and *M* is a causal mask preventing tokens from attending to future positions [1]. Multi-head attention executes multiple subspaces in parallel to capture simultaneous syntactic, semantic and coreference dependencies. To reduce memory bandwidth bottlenecks during long-context inference, modern architectures replace standard multi-head attention with Grouped-Query Attention (GQA) or DeepSeek's Multi-Head Latent Attention (MLA), which compresses Key–Value (KV) caches into low-rank latent vectors [17].

## 3.5 Transformer Architecture

Production frontier LLMs predominantly adopt decoder-only Transformer stacks comprising 32 to 128+ residual blocks. Each block applies pre-layer RMSNorm normalisation, masked self-attention with residual skip connections, a second RMSNorm, and either a dense feed-forward network or a sparse Mixture-of-Experts layer. Figure 2 depicts the complete decoder-only stack alongside the scaled dot-product attention mechanism.

[[FIGURE:fig02_transformer_architecture|Figure 2: Simplified Decoder-Only Transformer Block and Scaled Dot-Product Attention Detail. Original technical schematic adapted from Vaswani et al. [1] and modern LLM designs [17].]]

## 3.6 Pre-Training

Pre-training exposes the randomly initialised Transformer to trillions of tokens drawn from curated web text, academic literature, source code, synthetic textbooks and multimodal streams. Optimised via self-supervised next-token prediction (cross-entropy loss), pre-training encodes broad world knowledge, linguistic fluency and algorithmic patterns into model weights. Frontier pre-training runs in 2025–2026 span tens of thousands of liquid-cooled GPUs or TPUs running in mixed FP8 or BF16 precision, with Epoch AI estimating that top-tier training run costs have doubled roughly every eight months into the hundreds of millions of dollars [30].

## 3.7 Supervised Fine-Tuning

A raw pre-trained base model predicts plausible continuations rather than helpful responses. Supervised fine-tuning (SFT) adapts base weights on curated datasets of multi-turn instructions, code diffs, structured JSON schemas and tool-use trajectories. SFT teaches formatting conventions, refusal boundaries and conversational structure using a small fraction of pre-training compute.

## 3.8 Reinforcement Learning

Post-training alignment combines two complementary reinforcement learning paradigms. First, Reinforcement Learning from Human Feedback (RLHF) and Direct Preference Optimisation (DPO) align outputs with human aesthetic, helpfulness and safety preferences [6]. Second, outcome-based reinforcement learning with verifiable rewards—exemplified by OpenAI o1/o3 and DeepSeek-R1's Group Relative Policy Optimisation (GRPO)—rewards models directly when mathematical proofs verify or software unit tests pass [9], [18]. This verifiable RL stage induces emergent self-verification, error correction and systematic search behaviours without requiring human-annotated reasoning traces. Figure 3 summarises the end-to-end training and inference lifecycle.

[[FIGURE:fig03_training_inference_workflow|Figure 3: Modern Frontier AI Lifecycle — Pre-Training, SFT/Preference Alignment, Verifiable Reasoning RL and Test-Time Inference [6], [9], [18], [28].]]

## 3.9 Mixture-of-Experts Architectures

As dense Transformers scaled past 100 billion parameters, activating every weight for every token became prohibitively expensive during inference. Sparse Mixture-of-Experts (MoE) replaces monolithic feed-forward layers with dozens or hundreds of parallel sub-networks ("experts") governed by a lightweight gating router. For each token, the router activates only the top-*k* experts—typically 5% to 15% of total parameters. For example, DeepSeek-V3 contains 671 billion total parameters but activates only 37 billion per token [17]; Qwen3-235B-A22B activates 22 billion of 235 billion [21]; and Meta's Llama 4 Maverick activates 17 billion of 400 billion [20]. MoE decouples knowledge capacity (total parameters, bounded by HBM memory) from per-token FLOPs (active parameters), dramatically reducing inference latency and cost (Figure 4).

[[FIGURE:fig04_dense_vs_moe|Figure 4: Dense Transformer vs. Sparse Mixture-of-Experts (MoE) Parameter Activation. Sparse routing activates 5–15% of weights per token, decoupling capacity from compute [17], [20], [21].]]

## 3.10 Inference

Inference executes in two distinct computational phases. The **prefill phase** processes the entire input prompt in parallel, saturating accelerator matrix units (compute-bound) and populating the KV cache. The **decode phase** generates output tokens sequentially one at a time, loading model weights and the KV cache from High Bandwidth Memory (HBM) at every step (memory-bandwidth-bound). Consequently, inference throughput (tokens per second) scales primarily with accelerator memory bandwidth, while Time to First Token (TTFT) depends on prompt length, prefix caching and reasoning warm-up. Quantisation (FP8, INT4/FP4), speculative decoding and automatic prefix caching—which reuses KV states for repeated system prompts at 50%–90% lower cost—are now standard production optimisations [12], [14], [19].

## 3.11 Retrieval-Augmented Generation

Because static parametric weights become outdated after the training cut-off and remain prone to hallucinating obscure facts, enterprise systems widely deploy Retrieval-Augmented Generation (RAG). RAG embeds queries into vector representations, retrieves top-ranked passages from indexed corporate databases or hybrid lexical-semantic search engines, and injects verified evidence directly into the model's context window. Combined with million-token context windows, modern RAG architectures ground responses in traceable primary documents without expensive weight retraining.

## 3.12 Tool Use and External Integrations

Modern foundation models support native function calling and structured JSON output generation. Rather than attempting mental arithmetic or guessing live database states, models emit validated tool invocations—executing Python interpreters, SQL queries, shell commands, web searches or enterprise APIs—and condition subsequent reasoning on deterministic tool observations. Standardised integration protocols have accelerated interoperability between models and developer environments.

## 3.13 Reasoning and Test-Time Computation

The defining engineering insight of 2024–2026 is that intelligence scales along a second axis at inference time. By permitting a model to generate extended internal reasoning chains, run candidate code against test suites and iteratively refine hypotheses, test-time compute trading latency for accuracy yields dramatic gains on mathematics, algorithmic coding and scientific synthesis [9], [18], [28]. Leading 2026 APIs expose explicit reasoning-effort tiers (`minimal`, `low`, `medium`, `high`, `max`), allowing engineering teams to match compute expenditure dynamically to task difficulty [12], [14].

---

# Chapter 4 — Global AI Model Landscape

## 4.1 Major AI Developers

By December 2026, the global foundation model market is characterised by intense multi-polar competition across three primary geographies. In the United States, OpenAI, Anthropic, Google DeepMind, Meta, xAI, Microsoft, Amazon and NVIDIA anchor proprietary frontier research, hyperscale cloud distribution and accelerator silicon [12], [14], [16], [20], [23]–[25], [37]. In China, DeepSeek, Alibaba Qwen and Moonshot AI have reshaped global economics through open-weight sparse MoE architectures that rival proprietary US flagships at disruptive API prices [18], [19], [21], [27], [28]. In Europe and Canada, Mistral AI and Cohere lead sovereign enterprise and multilingual deployments [22], [26].

## 4.2 Proprietary Frontier Models

Proprietary API-only models retain narrow leadership at the absolute capability ceiling—particularly in unified multimodal reasoning, high-effort computer use and deep scientific synthesis. OpenAI's portfolio progressed from GPT-4o (May 2024) and o1 (December 2024) through GPT-4.1 and o3/o4-mini (April 2025), GPT-5 (August 2025), GPT-5.6 Sol/Terra (mid-2026) and GPT-6.3 Astra (November 2026) [8]–[12]. Anthropic advanced from Claude 3.5 Sonnet and hybrid-reasoning Claude 3.7 Sonnet (February 2025) through Claude Sonnet 4.5 (September 2025) to the Claude 5 generation—including Claude Haiku 5.5, Claude Fable 5.2, Claude Sonnet 5.6 and Claude Opus 5.6 (December 2026) [13], [14]. Google DeepMind evolved from Gemini 1.5 Pro and Gemini 2.5 Pro/Flash (mid-2025) to Gemini 3 Pro/Flash (November–December 2025) and Gemini 3.1 Pro (2026), maintaining industry-leading native 1M–2M token multimodal context windows [15], [16]. xAI scaled rapidly from Grok 3 (February 2025) to the Grok 4.3–4.7 reasoning line in 2026 [23].

## 4.3 Open-Weight Models

Distinguishing **open-weight** from **open-source** licences is essential for enterprise compliance. Truly open-source releases under permissive licences (MIT or Apache 2.0)—such as DeepSeek-R1, Qwen3-235B-A22B, Microsoft Phi-4 and Mistral Small 4—permit unrestricted commercial self-hosting, fine-tuning and redistribution [18], [21], [22], [24]. By contrast, community-licensed open-weight models such as Meta's Llama 4 Scout (109B total / 17B active, 10M context) and Llama 4 Maverick (400B total / 17B active) impose specific usage thresholds or attribution clauses, while Cohere Command A (111B) uses a non-commercial CC-BY-NC weight licence alongside commercial API licensing [20], [26]. In late 2026, open-weight flagships including DeepSeek-V4 Pro, Qwen3.8-Max (~2.4T MoE) and Kimi K2 Thinking (~1T total / 32B active MoE) demonstrate that self-hostable architectures now compete directly with top proprietary models [19], [21], [27].

## 4.4 Small Language Models

Not every workload warrants a trillion-parameter cluster. Small language models (SLMs) and high-speed "flash" or "mini" tiers—including Microsoft Phi-4 (14.7B dense, MIT), Claude Haiku 5.5, Gemini 3 Flash, DeepSeek-V4.1 Flash, Mistral Small 4 and GPT-4o mini—deliver high throughput (145–290 tokens/second) and sub-dollar per-million-token pricing [8], [14], [16], [19], [22], [24], [31]. Trained with synthetic reasoning distillation and curated textbook data, modern SLMs run locally on workstation GPUs or edge devices for privacy-sensitive classification, drafting and student coursework.

## 4.5 Multimodal Models

Native multimodal processing of text, high-resolution images, documents, audio and long-form video has become a core differentiator. Gemini 3 Pro and 3.1 Pro process multi-hour video and audio natively within a 1M–2M context window [16]; GPT-4.1 achieved 72.0% on long-form Video-MME without subtitles [10]; and GPT-5.6 Sol, Kimi K3.1 Pro and Gemini 3.1 Pro exceed 83%–86% on college-level 10-option MMMU-Pro [12], [16], [27].

## 4.6 Coding-Specialised Models

Software engineering represents the highest-ROI commercial application of frontier AI. Anthropic's Claude Sonnet 5.6 and Opus 5.6, OpenAI's GPT-5.6 Sol, DeepSeek-V4 Pro and xAI's Grok 4.6 lead repository-level issue resolution, multi-file refactoring and automated test generation [12], [14], [19], [23], [33]. Crucially, coding excellence now depends as much on tool-calling reliability, long-context codebase comprehension and prompt-caching economics as on raw syntax generation.

## 4.7 Reasoning-Specialised Models

Dedicated and hybrid reasoning models—including Claude Fable 5.2, GPT-6.3 Astra, OpenAI o4-mini, DeepSeek-R1 and Kimi K2 Thinking—are optimised specifically for mathematical proof construction, graduate physics/chemistry synthesis and multi-step algorithmic planning [11], [12], [14], [18], [27].

## 4.8 Comparative Model Specification Tables

Figure 5 maps the 42-model dataset across release date and maximum context window, illustrating both the rapid expansion toward million-token windows and the proliferation of open-weight architectures. Table 1 summarises verified specifications for 15 representative frontier and open-weight models; the full 42-model specification database is provided in Appendix B and the accompanying workbook (`02_Model_Database`).

[[FIGURE:fig05_model_landscape|Figure 5: Global AI Model Release Timeline and Context Window Expansion (2020–2026), contrasting proprietary and open-weight releases across 42 verified models [4]–[27].]]

[[TABLE:T01_frontier_specs]]

## 4.9 Global Competition and Innovation

Stanford HAI's 2025–2026 assessments confirm that while US organisations still release the largest total number of notable foundation models, the capability gap between top US proprietary models and leading Chinese open-weight models has effectively closed [28]. Competitive pressure from DeepSeek, Qwen and Moonshot has forced global API price compression, accelerated open architectural research (such as MLA and FP8 native training) and lowered barriers to sovereign AI deployment across Asia and Europe [17]–[22], [27].
