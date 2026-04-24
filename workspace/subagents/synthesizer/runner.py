#!/usr/bin/env python3
import json
import sys
from pathlib import Path
from datetime import date

WORKSPACE = Path(__file__).parent.parent.parent
SYNTHESES_DIR = Path(__file__).parent / "syntheses"


def checkpoint(label, payload):
    print("\n" + "=" * 60)
    print(f"CHECKPOINT: {label}")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    print("=" * 60)
    print("Confirma (ok/si/yes) o cancela (no/stop): ", end="")
    r = input().strip().lower()
    return r in ("ok", "si", "yes", "s", "y")


def propose_pico(q, searches):
    return {
        "synthesis_question": q,
        "proposed_criteria": {
            "population": "Adult patients with suspected meningitis/encephalitis",
            "index_test": "QIAstat-Dx ME panel on CSF",
            "reference_standard": "Composite reference standard (culture, PCR, serology, clinical)",
            "outcomes": ["sensitivity", "specificity", "LR+", "LR-"],
            "design_filter": "Diagnostic accuracy studies (prospective or retrospective cohort, case-control)",
            "exclusions": "Reviews without primary data, animal studies, non-CSF specimens"
        },
        "note": "Amend proposed_criteria if needed before confirming."
    }


def run_triage(searches, appraisal_dir, pico):
    seen = {}
    for sp in searches:
        p = WORKSPACE / sp
        if not p.exists():
            print(f"WARNING: not found: {p}", file=sys.stderr)
            continue
        with open(p) as f:
            data = json.load(f)
        papers = data if isinstance(data, list) else data.get("papers", [])
        for paper in papers:
            pmid = str(paper.get("pmid", paper.get("PMID", "")))
            if not pmid:
                continue
            if pmid not in seen:
                seen[pmid] = {"pmid": pmid, "searches": [], "meta": paper}
            seen[pmid]["searches"].append(sp)
    triage = []
    gap_list = []
    for pmid, entry in seen.items():
        ap = appraisal_dir / pmid / "appraisal.json"
        if ap.exists():
            role = "core"
            reason = "Appraisal present; PICO match assumed — verify at checkpoint"
        else:
            role = "context"
            reason = "No appraisal available; background only"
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
        "n_discard": 0,
        "triage": triage,
        "gap_list": gap_list,
        "search_gap_list": []
    }


def build_evidence_body(triage_data, appraisal_dir, outcomes):
    evidence = {o: [] for o in outcomes}
    core_pmids = []
    for entry in triage_data["triage"]:
        if entry["role"] != "core":
            continue
        pmid = entry["pmid"]
        ap = appraisal_dir / pmid / "appraisal.json"
        if not ap.exists():
            continue
        with open(ap) as f:
            appraisal = json.load(f)
        gj = appraisal.get("global_judgment", {})
        rob_domains = appraisal.get("risk_of_bias", {})
        entry_data = {
            "pmid": pmid,
            "overall_rob": gj.get("risk_of_bias", "unknown"),
            "overall_applicability": gj.get("applicability", "unknown"),
            "summary": gj.get("summary", ""),
            "quadas2_domains": {
                "patient_selection": rob_domains.get("patient_selection", {}).get("domain_judgment", "unknown"),
                "index_test": rob_domains.get("index_test", {}).get("domain_judgment", "unknown"),
                "reference_standard": rob_domains.get("reference_standard", {}).get("domain_judgment", "unknown"),
                "flow_and_timing": rob_domains.get("flow_and_timing", {}).get("domain_judgment", "unknown")
            },
            "quantitative_data": {o: {"estimate": None, "ci95": None, "n": None} for o in outcomes}
        }
        core_pmids.append(entry_data)
        for o in outcomes:
            evidence[o].append(entry_data)
    return {"outcomes": evidence, "core_pmids": core_pmids}

def grade_dta_outcome(outcome, studies):
    return {
        "outcome": outcome,
        "n_studies": len(studies),
        "grade_framework": "GRADE-DTA (Hsu 2011)",
        "certainty": "PENDING",
        "domains": {
            "risk_of_bias": {
                "judgment": "PENDING",
                "justification": "From QUADAS-2 upstream appraisals"
            },
            "inconsistency": {
                "judgment": "PENDING",
                "justification": "Variation in Se/Sp across studies"
            },
            "indirectness": {
                "judgment": "PENDING",
                "justification": "PICO match assessment"
            },
            "imprecision": {
                "judgment": "PENDING",
                "justification": "CI width and sample size"
            },
            "publication_bias": {
                "judgment": "PENDING",
                "justification": "Feasibility note"
            }
        },
        "downgrade_factors": [],
        "upgrade_factors": []
    }


def main(input_path):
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
    triage_data = run_triage(scout_searches, appraisal_dir, pico)
    if not checkpoint("2 — Triage complete", triage_data):
        print("Cancelled at CHECKPOINT 2.")
        sys.exit(0)
    (project_dir / "triage.json").write_text(
        json.dumps(triage_data, indent=2, ensure_ascii=False)
    )
    evidence_body = build_evidence_body(triage_data, appraisal_dir, outcomes)
    (project_dir / "evidence_body.json").write_text(
        json.dumps(evidence_body, indent=2, ensure_ascii=False)
    )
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


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 runner.py <input.json>")
        sys.exit(1)
    main(sys.argv[1])
