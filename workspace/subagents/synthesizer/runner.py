#!/usr/bin/env python3
"""
synthesizer/runner.py — v0.1.0
Evidence synthesis subagent for Puka/OpenClaw.
Domain-agnostic. Topic is an input parameter, not a design constraint.

Checkpoints:
 1. PICO criteria proposal → JC approval → triage runs
 2. Triage complete → JC approval → evidence body + synthesis runs
 3. GRADE per outcome → JC approval per outcome → finalize

SOUL.md absolute rule: never fabricate estimates, citations, or GRADE
judgments not grounded in upstream artifacts.
"""

import json
import sys
from pathlib import Path
from datetime import date

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
WORKSPACE = Path(__file__).parent.parent.parent # workspace/
SYNTHESES_DIR = Path(__file__).parent / "syntheses"


# ---------------------------------------------------------------------------
# Checkpoint helper
# ---------------------------------------------------------------------------
def checkpoint(label: str, payload: dict) -> bool:
 """
 Present a checkpoint to JC via stdout and wait for confirmation.
 Returns True on 'ok'/'si'/'yes', False otherwise.
 """
 print(f"\n{'='*60}")
 print(f"CHECKPOINT: {label}")
 print(json.dumps(payload, indent=2, ensure_ascii=False))
 print(f"{'='*60}")
 print("Confirma para continuar (ok/si/yes) o cancela (no/stop): ", end="")
 response = input().strip().lower()
 return response in ("ok", "si", "yes", "s", "y")


# ---------------------------------------------------------------------------
# Step 0 — PICO criteria proposal
# ---------------------------------------------------------------------------
def propose_pico(synthesis_question: str, scout_searches: list[str]) -> dict:
 """
 Derive PICO inclusion/exclusion criteria from synthesis_question.
 Returns proposed criteria dict for JC approval.
 NOTE v0.1.0: criteria are proposed as structured text, not auto-derived.
 Puka fills this in by reading synthesis_question and corpus metadata.
 """
 criteria = {
 "synthesis_question": synthesis_question,
 "proposed_criteria": {
 "population": "PLACEHOLDER — specify patient population",
 "index_test": "PLACEHOLDER — specify index test",
 "reference_standard": "PLACEHOLDER — specify reference standard(s)",
 "outcomes": "PLACEHOLDER — specify outcomes of interest",
 "design_filter": "PLACEHOLDER — specify eligible study designs",
 "exclusions": "PLACEHOLDER — specify exclusion criteria"
 },
 "note": "Edit proposed_criteria before confirming checkpoint 1."
 }
 return criteria


# ---------------------------------------------------------------------------
# Step 1 — Triage
# ---------------------------------------------------------------------------
def run_triage(
 scout_searches: list[str],
 appraisal_dir: Path,
 pico_criteria: dict
) -> dict:
 """
 Assign role to each PMID across all scout searches.
 Roles: core | context | discard
 Emits gap_list and search_gap_list.
 """
 seen: dict[str, dict] = {}

 for search_path in scout_searches:
 p = WORKSPACE / search_path
 if not p.exists():
 print(f"WARNING: scout search not found: {p}", file=sys.stderr)
 continue
 with open(p) as f:
 data = json.load(f)
 papers = data if isinstance(data, list) else data.get("papers", [])
 for paper in papers:
 pmid = str(paper.get("pmid", paper.get("PMID", "")))
 if not pmid:
 continue
 if pmid not in seen:seen[pmid] = {"pmid": pmid, "searches": [], "meta": paper}
 seen[pmid]["searches"].append(search_path)

 triage = []
 gap_list = []

 for pmid, entry in seen.items():
 appraisal_path = appraisal_dir / f"{pmid}.json"
 has_appraisal = appraisal_path.exists()

 if has_appraisal:
 role = "core"
 reason = "Appraisal present; PICO match assumed — verify manually"
 else:
 role = "context"
 reason = "No appraisal available; citable for background only"
 gap_list.append(pmid)

 triage.append({
 "pmid": pmid,
 "role": role,
 "reason": reason,
 "searches": entry["searches"]
 })

 return {
 "run_date": date.today().isoformat(),
 "n_total": len(seen),
 "n_core": sum(1 for t in triage if t["role"] == "core"),
 "n_context": sum(1 for t in triage if t["role"] == "context"),
 "n_discard": sum(1 for t in triage if t["role"] == "discard"),
 "triage": triage,
 "gap_list": gap_list,
 "search_gap_list": [] # populated manually or in v0.2.0
 }


# ---------------------------------------------------------------------------
# Step 3 — Evidence body construction
# ---------------------------------------------------------------------------
def build_evidence_body(triage_data: dict, appraisal_dir: Path, outcomes: list[str]) -> dict:
 """
 Load appraisals for core PMIDs and group evidence by outcome.
 """
 evidence = {outcome: [] for outcome in outcomes}

 for entry in triage_data["triage"]:
 if entry["role"] != "core":
 continue
 pmid = entry["pmid"]
 appraisal_path = appraisal_dir / f"{pmid}.json"
 if not appraisal_path.exists():
 continue
 with open(appraisal_path) as f:
 appraisal = json.load(f)
 for outcome in outcomes:
 outcome_data = appraisal.get("outcomes", {}).get(outcome)
 if outcome_data:
 evidence[outcome].append({
 "pmid": pmid,
 "data": outcome_data,
 "rob_summary": appraisal.get("quadas2", {}).get("overall_rob", "unknown")
 })

 return {"outcomes": evidence}


# ---------------------------------------------------------------------------
# Step 5 — GRADE-DTA per outcome
# ---------------------------------------------------------------------------
def grade_dta_outcome(outcome: str, studies: list[dict]) -> dict:
 """
 GRADE-DTA framework (Hsu 2011) for one outcome.
 Returns structured judgment dict for JC checkpoint.
 NOTE v0.1.0: domain judgments are pre-populated as placeholders.
 Puka fills domain assessments based on evidence_body and appraisals.
 """
 return {
 "outcome": outcome,
 "n_studies": len(studies),
 "grade_framework": "GRADE-DTA (Hsu 2011)",
 "certainty": "PENDING — fill after domain assessment",
 "domains": {
 "risk_of_bias": {
 "judgment": "PENDING",
 "justification": "Derive from QUADAS-2 judgments in upstream appraisals"
 },
 "inconsistency": {
 "judgment": "PENDING",
 "justification": "Assess variation in Se/Sp estimates across studies"
 },
 "indirectness": {
 "judgment": "PENDING",
 "justification": "Assess PICO match: population, index test, reference standard"
 },
 "imprecision": {
 "judgment": "PENDING",
 "justification": "Assess CI width and sample size adequacy"
 },
 "publication_bias": {
 "judgment": "PENDING",
 "justification": "Feasibility note; asymmetry assessment if ≥10 studies"
 }
 },
 "downgrade_factors": [],
 "upgrade_factors": []
 }


# ---------------------------------------------------------------------------
# Main# ---------------------------------------------------------------------------
def main(input_path: str):
 with open(input_path) as f:
 config = json.load(f)

 project_tag = config["project_tag"]
 scout_searches = config["scout_searches"]
 appraisal_dir = WORKSPACE / config["appraisal_dir"]
 synthesis_question = config["synthesis_question"]
 outcomes = config["outcomes"]
 prisma_mode = config.get("prisma_mode", False)

 project_dir = SYNTHESES_DIR / project_tag
 project_dir.mkdir(parents=True, exist_ok=True)

 # --- CHECKPOINT 1: PICO criteria ---
 pico = propose_pico(synthesis_question, scout_searches)
 if not checkpoint("1 — PICO criteria proposal", pico):
 print("Cancelled at CHECKPOINT 1.")
 sys.exit(0)

 manifest = {
 "project_tag": project_tag,
 "synthesis_question": synthesis_question,
 "outcomes": outcomes,
 "prisma_mode": prisma_mode,
 "pico_criteria": pico["proposed_criteria"],
 "scout_searches": scout_searches,
 "appraisal_dir": str(appraisal_dir),
 "synthesis_level": None,
 "synthesis_level_rationale": None
 }
 (project_dir / "manifest.json").write_text(
 json.dumps(manifest, indent=2, ensure_ascii=False)
 )

 # --- STEP 1: Triage ---
 triage_data = run_triage(scout_searches, appraisal_dir, pico)

 # --- CHECKPOINT 2: Triage review ---
 if not checkpoint("2 — Triage complete", triage_data):
 print("Cancelled at CHECKPOINT 2.")
 sys.exit(0)

 (project_dir / "triage.json").write_text(
 json.dumps(triage_data, indent=2, ensure_ascii=False)
 )

 # --- STEP 3: Evidence body ---
 evidence_body = build_evidence_body(triage_data, appraisal_dir, outcomes)
 (project_dir / "evidence_body.json").write_text(
 json.dumps(evidence_body, indent=2, ensure_ascii=False)
 )

 # --- STEP 5: GRADE per outcome (one checkpoint each) ---
 grade_table = {"project_tag": project_tag, "outcomes": []}
 for outcome in outcomes:
 studies = evidence_body["outcomes"].get(outcome, [])
 judgment = grade_dta_outcome(outcome, studies)
 if not checkpoint(f"3 — GRADE-DTA: {outcome}", judgment):
 print(f"Cancelled at CHECKPOINT 3 ({outcome}).")
 sys.exit(0)
 grade_table["outcomes"].append(judgment)

 (project_dir / "grade_table.json").write_text(
 json.dumps(grade_table, indent=2, ensure_ascii=False)
 )

 print(f"\nSynthesizer v0.1.0 complete. Artifacts in: {project_dir}")
 print("Next: produce synthesis.md manually or via Puka narrative step.")


if name == "__main__":
 if len(sys.argv) != 2:
 print("Usage: python runner.py <input.json>")
 sys.exit(1)
 main(sys.argv[1])
