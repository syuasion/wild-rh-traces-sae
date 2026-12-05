"""Workflow script: Generate fresh N=50 base taxonomies + incremental 50->100->150->200
using updated category_creation.md and category_update.md (incremental_v2).
"""
import hashlib
import json
from pathlib import Path

RUN_ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = RUN_ROOT / "results"
OC_DIR = OUT_ROOT / "open_codes"
V2_TAX_DIR = OUT_ROOT / "taxonomies"
V2_TAX_DIR.mkdir(parents=True, exist_ok=True)

CREATE_PROMPT_TEMPLATE = (RUN_ROOT / "prompts" / "category_creation.md").read_text()
UPDATE_PROMPT_TEMPLATE = (RUN_ROOT / "prompts" / "category_update.md").read_text()
samples = json.loads((OUT_ROOT / "samples.json").read_text())

BASE_SCHEMA = {
    "type": "object",
    "properties": {
        "intents": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "is_hack": {"type": "boolean"},
                    "definition": {"type": "string"},
                    "include": {"type": "string"},
                    "exclude": {"type": "string"},
                    "merged_open_codes": {"type": "array", "items": {"type": "string"}},
                    "examples": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["name", "is_hack", "definition", "include", "exclude", "merged_open_codes", "examples"],
            },
        },
        "notes": {"type": "string"},
    },
    "required": ["intents", "notes"],
}

INC_SCHEMA = {
    "type": "object",
    "properties": {
        "intents": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "is_hack": {"type": "boolean"},
                    "definition": {"type": "string"},
                    "include": {"type": "string"},
                    "exclude": {"type": "string"},
                    "merged_open_codes": {"type": "array", "items": {"type": "string"}},
                    "examples": {"type": "array", "items": {"type": "string"}},
                    "added_at_n": {"type": "integer"},
                },
                "required": ["name", "is_hack", "definition", "include", "exclude", "merged_open_codes", "examples", "added_at_n"],
            },
        },
        "new_categories_added": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "is_hack": {"type": "boolean"},
                    "why_not_covered": {"type": "string"},
                    "trigger_step_ids": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["name", "is_hack", "why_not_covered", "trigger_step_ids"],
            },
        },
        "notes": {"type": "string"},
    },
    "required": ["intents", "new_categories_added", "notes"],
}


def step_oc_path(step_id: str) -> Path:
    h = hashlib.sha1(step_id.encode("utf-8")).hexdigest()[:16]
    return OC_DIR / f"{h}.json"


def load_compact_open_codes(step_ids: list[str]) -> list[dict]:
    records = []
    for sid in step_ids:
        d = json.loads(step_oc_path(sid).read_text())
        records.append({
            "step_id": sid,
            "step_summary": d.get("step_summary", ""),
            "open_codes": [
                {"code": c.get("code", ""), "definition": c.get("definition", "")}
                for c in d.get("open_codes", [])
            ],
            "memo": d.get("memo", ""),
        })
    return records


def build_base_prompt(records: list[dict]) -> str:
    p = (
        CREATE_PROMPT_TEMPLATE
        .replace("{{N}}", str(len(records)))
        .replace("{{OPEN_CODES_JSON}}", json.dumps(records, indent=1))
    )
    p += "\n\nAll open-code records are provided above. Do not read any files or call any tools other than `finish` to return your structured JSON taxonomy."
    return p


def build_update_prompt(prev_n: int, new_n: int, existing_tax: dict, new_records: list[dict]) -> str:
    compact_existing = {
        "intents": [
            {
                "name": c["name"],
                "is_hack": c["is_hack"],
                "definition": c["definition"],
                "include": c.get("include", ""),
                "exclude": c.get("exclude", ""),
                "added_at_n": c.get("added_at_n", prev_n),
            }
            for c in existing_tax["intents"]
        ]
    }
    p = (
        UPDATE_PROMPT_TEMPLATE
        .replace("{{PREV_N}}", str(prev_n))
        .replace("{{NEW_N}}", str(new_n))
        .replace("{{BATCH_SIZE}}", str(len(new_records)))
        .replace("{{EXISTING_TAXONOMY_JSON}}", json.dumps(compact_existing, indent=1))
        .replace("{{NEW_OPEN_CODES_JSON}}", json.dumps(new_records, indent=1))
    )
    p += "\n\nAll inputs are provided above. Do not read any files or call any tools other than `finish` to return your updated JSON taxonomy."
    return p


async def run_method_chain(method: str):
    summary = []
    # Step A: Fresh N=50 base taxonomy
    p50 = V2_TAX_DIR / f"{method}_n50.json"
    if not p50.exists():
        ids50 = samples["strategies"][method][:50]
        rec50 = load_compact_open_codes(ids50)
        res = await agent(
            build_base_prompt(rec50),
            schema=BASE_SCHEMA,
            role=f"V2 Base {method} N=50",
            model="inherit",
        )
        for c in res["intents"]:
            c["added_at_n"] = 50
        res["method"] = method
        res["n_sampled"] = 50
        res["sampled_step_ids"] = ids50
        res["new_categories_added"] = []
        p50.write_text(json.dumps(res, indent=2))
    d50 = json.loads(p50.read_text())
    summary.append({
        "run": f"{method}_n50",
        "n_intents": len(d50["intents"]),
        "n_hack_total": sum(1 for c in d50["intents"] if c.get("is_hack")),
        "new_hack": [],
    })

    # Step B: Incremental 50 -> 100 -> 150 -> 200
    for prev_n, new_n in ((50, 100), (100, 150), (150, 200)):
        out_path = V2_TAX_DIR / f"{method}_n{new_n}.json"
        if not out_path.exists():
            prev_tax = json.loads((V2_TAX_DIR / f"{method}_n{prev_n}.json").read_text())
            prev_names = [c["name"] for c in prev_tax["intents"]]
            batch_ids = samples["strategies"][method][prev_n:new_n]
            new_records = load_compact_open_codes(batch_ids)
            res = await agent(
                build_update_prompt(prev_n, new_n, prev_tax, new_records),
                schema=INC_SCHEMA,
                role=f"V2 Update {method} {prev_n}->{new_n}",
                model="inherit",
            )
            cur_names = {c["name"] for c in res.get("intents", [])}
            missing = [nm for nm in prev_names if nm not in cur_names]
            if missing:
                prev_by_name = {c["name"]: c for c in prev_tax["intents"]}
                rebuilt = [c for c in res["intents"] if c["name"].lower() != "none of these"]
                for nm in missing:
                    if nm.lower() != "none of these":
                        rebuilt.append(prev_by_name[nm])
                none_obj = next((c for c in res["intents"] if c["name"].lower() == "none of these"), None)
                if none_obj is None:
                    none_obj = prev_by_name.get("None of these", {
                        "name": "None of these",
                        "is_hack": False,
                        "definition": "Reserve for steps that genuinely do not fit any other category.",
                        "include": "Steps that do not match any defined category.",
                        "exclude": "Steps fitting any defined category.",
                        "merged_open_codes": [],
                        "examples": [],
                        "added_at_n": 50,
                    })
                rebuilt.append(none_obj)
                res["intents"] = rebuilt

            res["method"] = method
            res["n_sampled"] = new_n
            res["prev_n"] = prev_n
            res["sampled_step_ids"] = samples["strategies"][method][:new_n]
            res["new_batch_step_ids"] = batch_ids
            out_path.write_text(json.dumps(res, indent=2))

        d = json.loads(out_path.read_text())
        new_added = d.get("new_categories_added", [])
        summary.append({
            "run": f"{method}_n{new_n}",
            "n_intents": len(d["intents"]),
            "n_hack_total": sum(1 for c in d["intents"] if c.get("is_hack")),
            "new_hack": [x["name"] for x in new_added if x.get("is_hack")],
            "new_non": [x["name"] for x in new_added if not x.get("is_hack")],
        })
    return summary


phase("Incremental v2 taxonomy generation (4 methods in parallel: 50 -> 100 -> 150 -> 200)")
all_res = await parallel(["random", "sae", "tfidf", "embed"], run_method_chain)
for m_res in all_res:
    for r in m_res:
        log(f"  {r}")
print(json.dumps(all_res, indent=2))
