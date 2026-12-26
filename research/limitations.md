# PROJECT ATLAS — Research Limitations

1. **Undisclosed Proprietary Architectures:** OpenAI, Anthropic, Google DeepMind and xAI do not disclose exact parameter counts, active expert ratios or training compute for most commercial models (`N/D`).
2. **Benchmark Saturation & Contamination:** Static public datasets experience rapid saturation and potential training-set contamination; live and held-out evaluations remain partial across model families.
3. **Hidden Reasoning Token Billing:** Reasoning models bill internal chain-of-thought tokens as output tokens, meaning nominal per-million-token prices understate effective cost per completed task when reasoning effort is high.
4. **Sparse Cross-Benchmark Coverage:** Not every model is evaluated under identical harnesses across all 8 capability domains; accordingly, category-specific leaderboards remain primary and any composite index reports explicit coverage percentages.
5. **Hardware Power vs. Measured Consumption:** Hardware TDP/TBP specifications represent thermal design ceilings, not measured average facility electricity consumption.
