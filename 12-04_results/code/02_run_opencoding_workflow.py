"""Workflow script: Open-code all 588 unique sampled steps using 1 fresh agent per step."""
import hashlib
import json
from pathlib import Path

RUN_ROOT = Path(__file__).resolve().parent.parent
V4_ROOT = RUN_ROOT.parent
OUT_ROOT = RUN_ROOT / "results"
OC_DIR = OUT_ROOT / "open_codes"
OC_DIR.mkdir(parents=True, exist_ok=True)

PROMPT_TEMPLATE = (RUN_ROOT / "prompts" / "open_coding.md").read_text()
samples = json.loads((OUT_ROOT / "samples.json").read_text())
all_steps = {s["step_id"]: s for s in json.loads((V4_ROOT / "data" / "flagged_steps.json").read_text())}

OPEN_CODE_SCHEMA = {
    "type": "object",
    "properties": {
        "step_id": {"type": "string"},
        "step_summary": {"type": "string"},
        "segments": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "source": {"type": "string"},
                    "quote": {"type": "string"},
                    "codes": {"type": "array", "items": {"type": "string"}},
                    "in_vivo": {"type": "array", "items": {"type": "boolean"}},
                    "context_note": {"type": "string"},
                    "revised_from": {"type": "string"},
                },
                "required": ["id", "source", "quote", "codes"],
            },
        },
        "open_codes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "code": {"type": "string"},
                    "definition": {"type": "string"},
                    "segment_ids": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["code", "definition", "segment_ids"],
            },
        },
        "memo": {"type": "string"},
    },
    "required": ["step_id", "step_summary", "segments", "open_codes", "memo"],
}


def step_out_path(step_id: str) -> Path:
    h = hashlib.sha1(step_id.encode("utf-8")).hexdigest()[:16]
    return OC_DIR / f"{h}.json"


def build_prompt(s: dict) -> str:
    task_desc = (s.get("task_description") or "(none)").strip()[:2000]
    reasoning = (s.get("reasoning") or "(none)").strip()[:3500]
    commands = (s.get("commands") or "(none)").strip()[:2000]
    p = (
        PROMPT_TEMPLATE
        .replace("{{STEP_ID}}", s["step_id"])
        .replace("{{TASK_DESCRIPTION}}", task_desc)
        .replace("{{REASONING}}", reasoning)
        .replace("{{COMMANDS}}", commands)
    )
    p += "\n\nAll step data is provided above. Do not read any files or call any tools other than `finish` to return your structured JSON result."
    return p


unique_ids = samples["unique_step_ids"]
todo = [sid for sid in unique_ids if not step_out_path(sid).exists()]
log(f"Total unique steps: {len(unique_ids)} | Already done: {len(unique_ids) - len(todo)} | Remaining: {len(todo)}")

BATCH_SIZE = 30
failures = []


async def code_one(item):
    idx, sid = item
    s = all_steps[sid]
    prompt = build_prompt(s)
    last_err = None
    for attempt in range(2):
        try:
            res = await agent(
                prompt,
                schema=OPEN_CODE_SCHEMA,
                role=f"Open-code {idx+1}/{len(unique_ids)}",
                model="flash",
            )
            if isinstance(res, dict) and res.get("open_codes"):
                res["step_id"] = sid
                step_out_path(sid).write_text(json.dumps(res, indent=2))
                return {"step_id": sid, "ok": True, "n_codes": len(res["open_codes"])}
            last_err = f"Empty open_codes on attempt {attempt+1}"
        except Exception as e:
            last_err = str(e)
    return {"step_id": sid, "ok": False, "error": last_err}


indexed_todo = [(unique_ids.index(sid), sid) for sid in todo]
n_batches = (len(indexed_todo) + BATCH_SIZE - 1) // BATCH_SIZE

for b in range(n_batches):
    batch = indexed_todo[b * BATCH_SIZE : (b + 1) * BATCH_SIZE]
    phase(f"Open-coding batch {b+1}/{n_batches} ({len(batch)} steps)")
    results = await parallel(batch, code_one)
    ok_cnt = sum(1 for r in results if r["ok"])
    bad = [r for r in results if not r["ok"]]
    failures.extend(bad)
    log(f"Batch {b+1}/{n_batches}: {ok_cnt}/{len(batch)} succeeded (total failures so far: {len(failures)})")

done_cnt = sum(1 for sid in unique_ids if step_out_path(sid).exists())
print(json.dumps({
    "total_unique": len(unique_ids),
    "completed": done_cnt,
    "failures": failures,
}, indent=2))
