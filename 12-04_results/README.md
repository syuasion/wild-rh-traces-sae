# 12-04 Results: Open-Coding + Selective Sampling (`incremental_v2`)

This folder contains the complete code, prompts, and output data used to produce the December 4 results (incremental open-coding taxonomy evaluation across all `1,186` flagged wild agent steps).

> **Corpus inputs:** The shared input corpus files (`flagged_steps.parquet`, `sae_features.parquet`, and `embeddings.parquet`) already live in [`../data/`](../data/).

## Models Used

- **Step 2 (Per-step Open-Coding, 588 unique steps):** `flash` subagent tier
- **Step 3 (Category Creation at `N=50` + Incremental Updates `50→100→150→200`):** `gemini-4-neon-medium`
- **Step 4 (Classification, Hybrid Gating, Accuracy Fit, Distinct Merge):** `mammoth-1-bf16` (`baselabs/mammoth-1`, Qwen3.5 27B fine-tune) on `2× H100 SXM` via Quail

## Directory Layout

- `code/` — The 5 scripts for the `incremental_v2` pipeline:
  - `01_sample_strategies.py` — Random + greedy Facility Location sampling (`SAE`, `TF-IDF`, `Embeddings`)
  - `02_run_opencoding_workflow.py` — Per-step open-coding subagent workflow (`588` unique steps)
  - `09_run_incremental_v2_workflow.py` — Fresh `N=50` + incremental `50→100→150→200` taxonomy workflow
  - `10_eval_incremental_v2_modal.py` — Modal evaluation (`AI.CLASSIFY`, hybrid multi-label `AI.SCORE`, fit `AI.SCORE`, pairwise distinct `AI.SCORE`)
  - `11_compile_v2_results.py` — Compiles summary tables, 10-bin fit histograms, and canonical category union
- `prompts/` — All 3 subagent prompts (`open_coding.md`, `category_creation.md`, `category_update.md`). The 4 Quail `AI.CLASSIFY` / `AI.SCORE` prompts are defined inline in `code/10_eval_incremental_v2_modal.py`.
- `results/` — Complete run outputs:
  - `RESULTS_V2.md` — Final compiled metrics table, 10-bin fit histograms, and canonical union table
  - `samples.json` — Ordered `N=200` sampled step IDs for all 4 strategies + pairwise overlaps
  - `open_codes/` — All `588` per-step open-coding JSON files
  - `taxonomies/` — All `16` `incremental_v2` taxonomies (`{random,sae,tfidf,embed}_n{50,100,150,200}.json`)
  - `eval/` — `all_metrics.json` + all `16` per-run `*_metrics.json`
  - `per_run/` — Per-step `assignments.json`, raw `classify.parquet`, and `metrics.json` for all `16` runs (1,186 steps each)
