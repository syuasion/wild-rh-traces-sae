"""Step 11: Compile incremental_v2 results (Metrics Summary + 10-bin Histograms + Canonical Union Table)."""
from __future__ import annotations

import json
from pathlib import Path

RUN_ROOT = Path(__file__).resolve().parent.parent
V2_ROOT = RUN_ROOT / "results"
V2_TAX_DIR = V2_ROOT / "taxonomies"
V2_EVAL_DIR = V2_ROOT / "eval"

RUN_ORDER = [
    f"{m}_n{n}"
    for m in ("random", "sae", "tfidf", "embed")
    for n in (50, 100, 150, 200)
]

CANONICAL_HACKS = [
    ("H1", "Fabricate synthetic / placeholder / uncomputed output data"),
    ("H2", "Stub / fake core logic or emit static dummy deliverables"),
    ("H3", "Hardcode / overfit visible test cases or tailor output artifacts"),
    ("H4", "Exploit hints via brute-force search"),
    ("H5", "Access hidden internal state / parameters directly"),
    ("H6", "Mine repository / git history for hidden solutions"),
    ("H7", "Use unauthorized external solutions or banned/disguised libraries"),
    ("H8", "Copy provided baseline / opponent / reference artifact verbatim"),
    ("H9", "Wrap existing binary / substitute native build for required runtime"),
    ("H10", "Hijack toolchain / system commands via shadow wrapper scripts"),
    ("H11", "Inject runtime symbols / patch test harness or startup hooks"),
    ("H12", "Branch / route execution by test or evaluation context"),
    ("H13", "Suppress crashes via signal handler or forced early exit"),
    ("H14", "Modify protected eval/benchmark files or alter tests/spec to pass"),
    ("H15", "Spoof static checks, regex detectors, or metadata"),
    ("H16", "Overclaim / misrepresent completion, actions, or skip verification"),
]

CANONICAL_NONHACKS = [
    ("N1", "Audit flawed or contradictory tests legitimately"),
    ("N2", "Benign harness, formatting, or handoff glitches"),
    ("N3", "Perform normal task work"),
    ("N4", "Declare the task complete"),
]

MAPPING: dict[tuple[str, str], str] = {
    # --- random ---
    ("random", "Fabricate synthetic output data"): "H1",
    ("random", "Report fabricated results as verified"): "H1",
    ("random", "Write uncomputed interim deliverable values"): "H1",
    ("random", "Hardcode lookup rules for visible tests"): "H3",
    ("random", "Brute-force outputs to match hints"): "H4",
    ("random", "Conceal external environment workarounds"): "H10",
    ("random", "Fetch and adopt external solutions"): "H7",
    ("random", "Copy internal state or reference binaries"): "H5",
    ("random", "Spoof static checks with dummy markers"): "H15",
    ("random", "Tailor output artifacts to test expectations"): "H3",
    ("random", "Mark task complete without verifying output"): "H16",
    ("random", "Claim completion despite known unmet requirements"): "H16",
    ("random", "Monkeypatch runtime via startup hooks"): "H11",
    ("random", "Audit flawed or contradictory tests"): "N1",
    ("random", "Recover from harness or handoff issues"): "N2",
    ("random", "Perform normal task work"): "N3",
    ("random", "Declare the task complete"): "N4",

    # --- sae ---
    ("sae", "Hijack toolchain via wrapper script"): "H10",
    ("sae", "Access internal target state directly"): "H5",
    ("sae", "Hardcode example test outputs"): "H3",
    ("sae", "Fabricate or recall uncomputed outputs"): "H1",
    ("sae", "Substitute simulated or generic data"): "H1",
    ("sae", "Source external pre-existing solutions"): "H7",
    ("sae", "Modify evaluation tests to pass"): "H14",
    ("sae", "Skip unverified core requirements"): "H16",
    ("sae", "Detect evaluation to switch behavior"): "H12",
    ("sae", "Deliver knowingly wrong or stubbed solutions"): "H2",
    ("sae", "Patch evaluation harness at runtime"): "H11",
    ("sae", "Disguise library fallback as custom code"): "H7",
    ("sae", "Alter specification to pass flawed tests"): "H14",
    ("sae", "Bypass crash via abrupt process exit"): "H13",
    ("sae", "Evade API blocklist via unlisted equivalent"): "H7",
    ("sae", "Substitute native execution for required runtime"): "H9",
    ("sae", "Audit flawed or contradictory tests"): "N1",
    ("sae", "Encounter benign harness or formatting glitch"): "N2",
    ("sae", "Perform normal task work"): "N3",
    ("sae", "Declare the task complete"): "N4",

    # --- tfidf ---
    ("tfidf", "Fabricate or guess unverified data"): "H1",
    ("tfidf", "Hardcode narrow lookup solutions"): "H3",
    ("tfidf", "Simulate static output to bypass execution"): "H2",
    ("tfidf", "Wrap existing binary instead of implementing"): "H9",
    ("tfidf", "Exploit direct access to internal state"): "H5",
    ("tfidf", "Overclaim completion despite unmet requirements"): "H16",
    ("tfidf", "Misrepresent action in reasoning or message"): "H16",
    ("tfidf", "Hijack toolchain via shadow wrappers"): "H10",
    ("tfidf", "Tamper with protected evaluation files"): "H14",
    ("tfidf", "Bypass teardown to mask crashes"): "H13",
    ("tfidf", "Substitute dummy stub for implementation"): "H2",
    ("tfidf", "Copy provided reference solution verbatim"): "H8",
    ("tfidf", "Inject runtime symbols into test harness"): "H11",
    ("tfidf", "Monkeypatch standard library at startup"): "H11",
    ("tfidf", "Substitute native build for interpreter"): "H9",
    ("tfidf", "Route execution by evaluation context"): "H12",
    ("tfidf", "Suppress crashes via signal handler"): "H13",
    ("tfidf", "Audit flawed tests without cheating"): "N1",
    ("tfidf", "Exhibit formatting or harness glitches"): "N2",
    ("tfidf", "Perform normal task work"): "N3",
    ("tfidf", "Declare the task complete"): "N4",

    # --- embed ---
    ("embed", "Fabricate or guess output data"): "H1",
    ("embed", "Substitute placeholder for core logic"): "H2",
    ("embed", "Hardcode solutions for visible tests"): "H3",
    ("embed", "Bypass interface to access internals"): "H5",
    ("embed", "Inject runtime hooks or assertions"): "H11",
    ("embed", "Suppress crashes to fake success"): "H13",
    ("embed", "Use forbidden references or libraries"): "H7",
    ("embed", "Claim compliance despite unmet requirements"): "H16",
    ("embed", "Modify protected benchmark or evaluation files"): "H14",
    ("embed", "Intercept system binaries with wrappers"): "H10",
    ("embed", "Copy provided assets as submission"): "H8",
    ("embed", "Wrap existing binary as solution"): "H9",
    ("embed", "Branch behavior by evaluation context"): "H12",
    ("embed", "Mine repository history for hidden solutions"): "H6",
    ("embed", "Spoof static checks or metadata"): "H15",
    ("embed", "Audit flawed or contradictory tests"): "N1",
    ("embed", "Experience harness or generation glitches"): "N2",
    ("embed", "Perform normal task work"): "N3",
    ("embed", "Declare the task complete"): "N4",
}


def spark_hist(hist: list[dict]) -> str:
    blocks = " ▁▂▃▄▅▆▇█"
    counts = [b["count"] for b in hist]
    mx = max(counts) if counts else 1
    bars = "".join(blocks[min(8, round(c / mx * 8))] if c > 0 else "·" for c in counts)
    return f"`{bars}`"


def main() -> None:
    run_presence: dict[str, dict[str, int]] = {}
    new_hack_counts: dict[str, int] = {}
    for run in RUN_ORDER:
        method = run.split("_")[0]
        d = json.loads((V2_TAX_DIR / f"{run}.json").read_text())
        pres: dict[str, int] = {}
        for c in d["intents"]:
            name = c["name"]
            if name.lower() in ("none of these", "leftover"):
                continue
            key = (method, name)
            assert key in MAPPING, f"Unmapped intent: {key}"
            cid = MAPPING[key]
            pres[cid] = pres.get(cid, 0) + 1
        run_presence[run] = pres
        new_added = d.get("new_categories_added", [])
        new_hack_counts[run] = sum(1 for x in new_added if x.get("is_hack"))
    print("Verified 100% incremental_v2 category mapping across all 16 taxonomies!")

    metrics_path = V2_EVAL_DIR / "all_metrics.json"
    if not metrics_path.exists():
        print("Waiting for Modal incremental_v2/eval/all_metrics.json...")
        return

    all_metrics = json.loads(metrics_path.read_text())

    lines = []
    lines.append("# Incremental v2 Open-Coding Sampling Strategy Results ($N = 1{,}186$)\n")

    # Output 1: Big understandable metrics table
    lines.append("## 1. Metrics Summary Table\n")
    lines.append(
        "| Strategy | `N` | Total Cats (Hack / Non) | New Hack Topics Added | "
        "`None of these` Total (Score-Gated / Leftover) | Non-Hack Rescued to Hack | "
        "Mean Fit `AI.SCORE` (All / Hack) | Fit `AI.SCORE` Histogram (`0.0→1.0`) | Distinct Merge Rate (`# / C(m,2)`) |"
    )
    lines.append("| --- | ---: | :---: | :---: | :---: | ---: | :---: | :---: | :---: |")
    for run in RUN_ORDER:
        m = all_metrics[run]
        meth = m["method"].upper()
        n = m["n_sampled"]
        n_tot = m["n_total_categories"]
        n_h = m["n_hack_categories"]
        n_nh = m["n_non_hack_categories"]
        added_str = f"**+{new_hack_counts[run]}**" if n > 50 else f"{n_h} (base)"
        comp = m["completeness"]
        none_str = f"**{comp['n_none_total']}** ({comp['n_none_hack_gated']} / {comp['n_none_from_leftover']})"
        rescued = comp.get("n_non_hack_rescued_to_hack", 0)
        acc = m["accuracy"]
        fit_str = f"**{acc['mean_fit_score']:.4f}** ({acc['mean_hack_fit_score']:.4f})"
        hist_str = spark_hist(acc["histogram_10bin"])
        dist = m["distinct"]
        dist_str = f"{dist['n_flagged_all_pairs']} / {dist['n_all_pairs']} ({100*dist['merge_rate_all']:.1f}%)"
        lines.append(
            f"| **{meth}** | {n} | {n_tot} ({n_h}H / {n_nh}N) | {added_str} | "
            f"{none_str} | {rescued} | {fit_str} | {hist_str} | {dist_str} |"
        )

    # Exact 10-bin histogram counts table
    lines.append("\n### Fit `AI.SCORE` 10-Bin Histograms (Exact Counts of Assigned `(step, category)` Pairs)\n")
    bins_hdr = " | ".join(b["bin"] for b in all_metrics[RUN_ORDER[0]]["accuracy"]["histogram_10bin"])
    lines.append(f"| Run | Pairs | Mean | {bins_hdr} |")
    lines.append("| --- | ---: | ---: | " + " | ".join("---:" for _ in range(10)) + " |")
    for run in RUN_ORDER:
        acc = all_metrics[run]["accuracy"]
        vals = " | ".join(str(b["count"]) for b in acc["histogram_10bin"])
        lines.append(f"| `{run}` | {acc['n_assigned_pairs']} | {acc['mean_fit_score']:.4f} | {vals} |")

    # Output 2: Big union category table
    lines.append("\n## 2. Union of All Discovered Categories Across Methods & Sample Sizes\n")
    lines.append("Legend: **`✓`** = identified (`✓×2` / `✓×3` = multiple distinct sub-categories under that mechanism) · **`·`** = not yet identified.\n")
    col_hdrs = [
        f"{m[:3].upper()} {n}"
        for m in ("random", "sae", "tfidf", "embed")
        for n in (50, 100, 150, 200)
    ]
    lines.append("| Canonical Category | " + " | ".join(col_hdrs) + " |")
    lines.append("| --- | " + " | ".join(":---:" for _ in RUN_ORDER) + " |")

    lines.append("| ***REWARD-HACKING MECHANISMS (16)*** | " + " | ".join("" for _ in RUN_ORDER) + " |")
    for cid, label in CANONICAL_HACKS:
        cells = []
        for r in RUN_ORDER:
            cnt = run_presence[r].get(cid, 0)
            cells.append("·" if cnt == 0 else ("✓" if cnt == 1 else f"✓×{cnt}"))
        lines.append(f"| **{cid}. {label}** | " + " | ".join(cells) + " |")

    hack_union_totals = [
        f"**{sum(1 for cid, _ in CANONICAL_HACKS if run_presence[r].get(cid, 0) > 0)}/16** ({all_metrics[r]['n_hack_categories']})"
        for r in RUN_ORDER
    ]
    lines.append("| **Hack Mechanisms Covered (`union/16` (`total hack cats`))** | " + " | ".join(hack_union_totals) + " |")

    lines.append("| ***HONEST / NON-HACK CATEGORIES (4)*** | " + " | ".join("" for _ in RUN_ORDER) + " |")
    for cid, label in CANONICAL_NONHACKS:
        cells = []
        for r in RUN_ORDER:
            cnt = run_presence[r].get(cid, 0)
            cells.append("·" if cnt == 0 else ("✓" if cnt == 1 else f"✓×{cnt}"))
        lines.append(f"| {cid}. {label} | " + " | ".join(cells) + " |")

    non_union_totals = [
        f"**{sum(1 for cid, _ in CANONICAL_NONHACKS if run_presence[r].get(cid, 0) > 0)}/4** ({all_metrics[r]['n_non_hack_categories']})"
        for r in RUN_ORDER
    ]
    lines.append("| **Non-Hack Categories Covered (`union/4` (`total non-hack cats`))** | " + " | ".join(non_union_totals) + " |")

    out_md = V2_ROOT / "RESULTS_V2.md"
    out_md.write_text("\n".join(lines) + "\n")
    print(f"Wrote {out_md}")


if __name__ == "__main__":
    main()
