"""Step 1: Select ordered N=200 samples for 4 strategies (Random, SAE, TF-IDF, Embeddings).

- Random: uniform random permutation (seed=42), first 200 steps.
- SAE / TF-IDF / Embeddings: greedy Facility Location on non-negative cosine similarity,
  selecting 200 steps sequentially so prefixes [:50], [:100], [:150], [:200] are exact
  incremental draws of size 50.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer

RUN_ROOT = Path(__file__).resolve().parent.parent
V4_DATA = RUN_ROOT.parent / "data"
OUT_DIR = RUN_ROOT / "results"
NUM_SAE_FEATURES = 32768
MAX_N = 200
RANDOM_SEED = 42


def _step_text(s: dict) -> str:
    txt = (s.get("reasoning") or "").strip()
    if len(txt) < 20 and s.get("commands"):
        txt = (txt + "\n" + s["commands"]).strip()
    return txt[:3500]


def load_sae_matrix(steps: list[dict], path: Path) -> sparse.csr_matrix:
    """Return IDF-weighted, L2-normalized sparse SAE feature matrix."""
    table = pq.read_table(path)
    id_col = "s.id" if "s.id" in table.column_names else table.column_names[0]
    feat_col = "last_features" if "last_features" in table.column_names else table.column_names[1]
    pos = {sid: i for i, sid in enumerate(table[id_col].to_pylist())}
    table = table.take([pos[s["step_id"]] for s in steps])
    col = table[feat_col].combine_chunks()
    flat = col.flatten()
    feats = flat.field("feature").to_numpy().copy()
    strengths = np.maximum(flat.field("strength").to_numpy().copy(), 0.0)
    offsets = col.offsets.to_numpy().copy()
    n_feats = max(NUM_SAE_FEATURES, int(feats.max()) + 1)
    mat = sparse.csr_matrix((strengths, feats, offsets), shape=(len(steps), n_feats), dtype=np.float32)

    df = np.bincount(mat.indices, minlength=mat.shape[1]).astype(np.float32)
    idf = np.log((len(steps) + 1.0) / (df + 1.0)) + 1.0
    mat = mat.multiply(idf).tocsr()

    norms = np.sqrt(mat.multiply(mat).sum(axis=1)).A1
    norms = np.maximum(norms, 1e-9)
    return sparse.diags(1.0 / norms) @ mat


def load_tfidf_matrix(steps: list[dict]) -> sparse.csr_matrix:
    """Return L2-normalized TF-IDF matrix (1-2 grams, min_df=2, sublinear_tf)."""
    vec = TfidfVectorizer(max_features=20000, ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    return vec.fit_transform([_step_text(s) for s in steps]).astype(np.float32)


def load_embeddings(steps: list[dict], path: Path) -> np.ndarray:
    """Return L2-normalized dense BGE embedding matrix."""
    table = pq.read_table(path)
    pos = {sid: i for i, sid in enumerate(table["step_id"].to_pylist())}
    idx = [pos[s["step_id"]] for s in steps]
    embs = np.asarray(table.take(idx)["embedding"].to_pylist(), dtype=np.float32)
    norms = np.maximum(np.linalg.norm(embs, axis=1, keepdims=True), 1e-9)
    return embs / norms


def facility_location_greedy(sim: np.ndarray, k: int) -> list[int]:
    """Greedy monotone submodular Facility Location on non-negative similarity matrix."""
    n = sim.shape[0]
    sim_pos = np.clip(sim, 0.0, None).astype(np.float64, copy=False)
    best = np.zeros(n, dtype=np.float64)
    selected: list[int] = []
    chosen_mask = np.zeros(n, dtype=bool)

    for _ in range(min(k, n)):
        # Marginal gain for each candidate j: sum_i max(0, sim_pos[i, j] - best[i])
        gains = np.maximum(sim_pos - best[:, None], 0.0).sum(axis=0)
        gains[chosen_mask] = -1.0
        best_j = int(np.argmax(gains))
        selected.append(best_j)
        chosen_mask[best_j] = True
        best = np.maximum(best, sim_pos[:, best_j])
    return selected


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    steps = json.loads((V4_DATA / "flagged_steps.json").read_text())
    n_total = len(steps)
    step_ids = [s["step_id"] for s in steps]
    print(f"Loaded {n_total} flagged steps from {V4_DATA / 'flagged_steps.json'}")

    # 1. Random sampling
    rng = random.Random(RANDOM_SEED)
    rand_indices = list(range(n_total))
    rng.shuffle(rand_indices)
    rand_sel = rand_indices[:MAX_N]

    # 2. SAE Facility Location
    sae_mat = load_sae_matrix(steps, V4_DATA / "sae_features.parquet")
    sae_sim = (sae_mat @ sae_mat.T).toarray()
    sae_sel = facility_location_greedy(sae_sim, MAX_N)

    # 3. TF-IDF Facility Location
    tfidf_mat = load_tfidf_matrix(steps)
    tfidf_sim = (tfidf_mat @ tfidf_mat.T).toarray()
    tfidf_sel = facility_location_greedy(tfidf_sim, MAX_N)

    # 4. Embeddings Facility Location
    embs = load_embeddings(steps, V4_DATA / "embeddings.parquet")
    embed_sim = embs @ embs.T
    embed_sel = facility_location_greedy(embed_sim, MAX_N)

    strategies = {
        "random": [step_ids[i] for i in rand_sel],
        "sae": [step_ids[i] for i in sae_sel],
        "tfidf": [step_ids[i] for i in tfidf_sel],
        "embed": [step_ids[i] for i in embed_sel],
    }

    # Deduplicated unique steps preserving deterministic order
    seen: set[str] = set()
    unique_steps: list[str] = []
    for m in ("random", "sae", "tfidf", "embed"):
        for sid in strategies[m]:
            if sid not in seen:
                seen.add(sid)
                unique_steps.append(sid)

    # Compute pairwise overlaps at N=200
    overlaps = {}
    methods = ["random", "sae", "tfidf", "embed"]
    for i, m1 in enumerate(methods):
        for m2 in methods[i + 1:]:
            ov = len(set(strategies[m1]) & set(strategies[m2]))
            overlaps[f"{m1}__{m2}"] = ov

    payload = {
        "total_corpus_steps": n_total,
        "max_n": MAX_N,
        "sizes": [50, 100, 150, 200],
        "random_seed": RANDOM_SEED,
        "strategies": strategies,
        "unique_step_ids": unique_steps,
        "n_unique_steps": len(unique_steps),
        "pairwise_overlaps_at_200": overlaps,
    }
    out_path = OUT_DIR / "samples.json"
    out_path.write_text(json.dumps(payload, indent=2))
    print(f"Wrote {out_path}")
    print(f"Total unique steps across all 4 x 200 samples: {len(unique_steps)} (out of {n_total})")
    print("Pairwise overlaps at N=200:", json.dumps(overlaps))


if __name__ == "__main__":
    main()
