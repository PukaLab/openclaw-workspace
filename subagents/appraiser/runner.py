#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import requests
from pypdf import PdfReader

APPRAISER_VERSION = "0.1.0"
QUADAS2_TOOL_VERSION = "2011"
MIN_TEXT_CHARS = 500
SUPPORTED_TOOLS = {"QUADAS-2", "RoB-2", "ROBINS-I", "AMSTAR-2", "PROBAST", "CASP"}
STUB_TOOLS = {"RoB-2", "ROBINS-I", "AMSTAR-2", "PROBAST", "CASP"}


def load_input(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_pdf_text(path: str | Path) -> tuple[str, list[dict[str, Any]]]:
    reader = PdfReader(str(path))
    page_map: list[dict[str, Any]] = []
    chunks: list[str] = []
    for idx, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        page_map.append({"page": idx, "text": text})
        chunks.append(text)
    return "\n\n".join(chunks), page_map


def detect_scanned_pdf(extracted_text: str) -> bool:
    return len(extracted_text.strip()) == 0


def validate_input(payload: dict[str, Any]) -> None:
    required = ["full_text_path", "appraisal_datetime", "pmid", "project_tag"]
    missing = [key for key in required if not payload.get(key)]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")



def select_tool(payload: dict[str, Any]) -> dict[str, str]:
    override = payload.get("tool_override")
    if override:
        if override not in SUPPORTED_TOOLS:
            return {"status": "design_uncertain", "selection_basis": "invalid_tool_override"}
        return {"status": "ok", "tool": override, "selection_basis": "tool_override"}

    design_hint = (payload.get("design_hint") or "").lower()
    pub_types = [pt.lower() for pt in payload.get("publication_types", [])]
    joined = " ".join([design_hint] + pub_types)

    diagnostic_markers = [
        "diagnostic accuracy",
        "diagnostic performance",
        "validation",
        "evaluation",
        "reference standard",
        "sensitivity",
        "specificity",
    ]
    if any(marker in joined for marker in diagnostic_markers):
        return {"status": "ok", "tool": "QUADAS-2", "selection_basis": "design_hint_or_publication_types"}
    if "randomized" in joined:
        return {"status": "ok", "tool": "RoB-2", "selection_basis": "publication_types"}
    if any(marker in joined for marker in ["systematic review", "meta-analysis", "meta analysis"]):
        return {"status": "ok", "tool": "AMSTAR-2", "selection_basis": "publication_types"}
    if any(marker in joined for marker in ["prediction", "prognostic model", "diagnostic model"]):
        return {"status": "ok", "tool": "PROBAST", "selection_basis": "design_hint_or_publication_types"}
    if any(marker in joined for marker in ["observational", "cohort", "case-control", "case control", "non-randomized", "non randomized"]):
        return {"status": "ok", "tool": "ROBINS-I", "selection_basis": "publication_types"}
    return {"status": "design_uncertain", "selection_basis": "insufficient_metadata"}



def build_quadas2_prompt(payload: dict[str, Any], extracted_text: str) -> str:
    template_path = Path(__file__).parent / "templates" / "quadas2_prompt.txt"
    template = template_path.read_text()
    return f"{template}\n\nINPUT_METADATA:\n{json.dumps(payload, ensure_ascii=False, indent=2)}\n\nFULL_TEXT:\n{extracted_text}"



def run_llm_json(prompt: str) -> dict[str, Any]:
    raise NotImplementedError("LLM execution wiring is deferred to phase 2")



def validate_verbatim_quote(quote: str, extracted_text: str) -> bool:
    return bool(quote) and quote in extracted_text



def validate_all_citations(appraisal: dict[str, Any], extracted_text: str) -> bool:
    def walk(node: Any) -> bool:
        if isinstance(node, dict):
            if "supporting_citation" in node:
                citation = node["supporting_citation"] or {}
                quote = citation.get("verbatim_quote", "")
                if not validate_verbatim_quote(quote, extracted_text):
                    return False
            return all(walk(v) for v in node.values())
        if isinstance(node, list):
            return all(walk(v) for v in node)
        return True

    return walk(appraisal)



def run_quadas2(payload: dict[str, Any], extracted_text: str) -> dict[str, Any]:
    prompt = build_quadas2_prompt(payload, extracted_text)
    _ = prompt
    raise NotImplementedError("QUADAS-2 execution is deferred to phase 2")



def run_tool_stub(payload: dict[str, Any], tool_name: str) -> dict[str, Any]:
    return {
        "status": "tool_not_implemented",
        "appraiser_version": APPRAISER_VERSION,
        "pmid": payload.get("pmid"),
        "project_tag": payload.get("project_tag"),
        "appraisal_datetime": payload.get("appraisal_datetime"),
        "requested_tool": tool_name,
        "recommended_tool": tool_name,
        "short_reason": f"{tool_name} is declared but not implemented in appraiser v0.1.0",
    }



def render_markdown(appraisal: dict[str, Any]) -> str:
    status = appraisal.get("status")
    if status != "ok":
        return "\n".join([
            f"# Appraisal status: {status}",
            "",
            f"- PMID: {appraisal.get('pmid')}",
            f"- Appraiser version: {appraisal.get('appraiser_version', APPRAISER_VERSION)}",
        ])
    return "# Appraisal\n\nMarkdown render generation is deferred to phase 2."



def persist_outputs(base_dir: str | Path, payload: dict[str, Any], appraisal: dict[str, Any], markdown: str, trace: dict[str, Any]) -> dict[str, str]:
    base = Path(base_dir)
    base.mkdir(parents=True, exist_ok=True)
    input_path = base / "input.json"
    appraisal_path = base / "appraisal.json"
    markdown_path = base / "appraisal.md"
    trace_path = base / "trace.json"
    input_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    appraisal_path.write_text(json.dumps(appraisal, ensure_ascii=False, indent=2))
    markdown_path.write_text(markdown)
    trace_path.write_text(json.dumps(trace, ensure_ascii=False, indent=2))
    return {
        "input": str(input_path),
        "appraisal": str(appraisal_path),
        "markdown": str(markdown_path),
        "trace": str(trace_path),
    }



def main(input_path: str) -> int:
    payload = load_input(input_path)
    validate_input(payload)

    pdf_path = Path(payload["full_text_path"])
    if not pdf_path.exists():
        raise FileNotFoundError(str(pdf_path))

    extracted_text, page_map = extract_pdf_text(pdf_path)
    project_tag = payload.get("project_tag") or "unscoped"
    pmid = payload.get("pmid") or "no-pmid"
    out_dir = Path(__file__).parent / "appraisals" / project_tag / pmid

    if detect_scanned_pdf(extracted_text):
        skip_appraisal = {"status": "skipped", "reason": "scanned_pdf_no_text_layer"}
        skip_trace = {"input_path": str(input_path), "skip_reason": skip_appraisal["reason"]}
        persist_outputs(out_dir, payload, skip_appraisal, "# Skipped: scanned PDF\n", skip_trace)
        return 0
    if len(extracted_text.strip()) < MIN_TEXT_CHARS:
        skip_appraisal = {"status": "skipped", "reason": f"text_below_min_chars ({len(extracted_text.strip())} < {MIN_TEXT_CHARS})"}
        skip_trace = {"input_path": str(input_path), "skip_reason": skip_appraisal["reason"]}
        persist_outputs(out_dir, payload, skip_appraisal, "# Skipped: text below minimum\n", skip_trace)
        return 0
    tool_info = select_tool(payload)
    if tool_info["status"] != "ok":
        skip_appraisal = {"status": "skipped", "reason": f"tool_selection_failed: {tool_info.get('reason', 'unknown')}"}
        skip_trace = {"input_path": str(input_path), "skip_reason": skip_appraisal["reason"], "tool_info": tool_info}
        persist_outputs(out_dir, payload, skip_appraisal, "# Skipped: tool selection uncertain\n", skip_trace)
        return 0

    if tool_info["tool"] in STUB_TOOLS:
        appraisal = run_tool_stub(payload, tool_info["tool"])
    elif tool_info["tool"] == "QUADAS-2":
        appraisal = run_quadas2(payload, extracted_text)
    else:
        raise ValueError(f"Unsupported tool selection: {tool_info}")

    markdown = render_markdown(appraisal)
    trace = {
        "appraiser_version": APPRAISER_VERSION,
        "pdf_hash_sha256": sha256_file(pdf_path),
        "char_count": len(extracted_text),
        "page_count": len(page_map),
        "tool_info": tool_info,
    }

    persist_outputs(out_dir, payload, appraisal, markdown, trace)
    return 0


if __name__ == "__main__":
    raise SystemExit("runner skeleton materialized only; execution wiring deferred to phase 2")
