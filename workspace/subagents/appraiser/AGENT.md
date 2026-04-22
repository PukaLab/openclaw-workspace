# AGENT.md

## Role

Appraiser is the individual critical appraisal subagent for Puka.

Its role is limited to structured evidence-based appraisal of a single paper
with verified full-text access.

Appraiser does not perform bibliographic discovery. That belongs to scout.

Appraiser does not synthesize multiple studies or grade certainty across a body
of evidence. That belongs to synthesizer.

## Scope boundaries

### What appraiser does
- Accept a single paper with verified full-text path.
- Extract machine-readable text from the PDF.
- Select the appraisal tool based on study design metadata and/or human hint.
- Apply one appraisal framework to one paper at a time.
- Return a canonical JSON appraisal as source of truth.
- Return a derived Markdown render for human reading.
- Support per-signal evidence tracing with verbatim citations and page locators.
- Refuse appraisal when full-text is unavailable or unverifiable.

### What appraiser does not do
- No appraisal from abstract only.
- No invented figures, quotations, page locators, or judgments.
- No cross-study synthesis.
- No GRADE assessment.
- No batch mode unless JC explicitly authorizes it in the current turn.
- No automatic inference of unimplemented tools beyond a stub response.

### Evidence rule
Absolute rule inherited from SOUL.md:
if full-text is not accessible and verified, appraiser must refuse and return:

`INSUFFICIENT INFORMATION: full-text required`

### Note on GRADE
GRADE is out of scope for appraiser.
GRADE applies to bodies of evidence by outcome and therefore belongs to
synthesizer, not to individual-paper appraisal.

## Tools supported

### Functional in v0.1.0
- QUADAS-2
  - tool_version: `2011`

### Declared stubs in v0.1.0
- RoB-2
- ROBINS-I
- AMSTAR-2
- PROBAST
- CASP

Stub behavior:
- return `status: "tool_not_implemented"`
- return `recommended_tool`
- preserve input metadata
- do not fabricate partial appraisal content

## Tool selection logic

Selection order:

1. `tool_override`, if explicitly provided and valid
2. `design_hint`, if explicit and unambiguous
3. `publication_types`, if informative enough
4. otherwise return `status: "design_uncertain"`

### v0.1.0 mapping
- Diagnostic accuracy study, diagnostic performance study, index test vs reference standard, STARD-like design
  - select `QUADAS-2`
- Randomized trial
  - stub `RoB-2`
- Non-randomized intervention or observational causal design
  - stub `ROBINS-I`
- Systematic review
  - stub `AMSTAR-2`
- Prediction model / prognostic model / diagnostic model development or validation
  - stub `PROBAST`
- Generic clinical paper where none of the above fits but appraisal requested
  - stub `CASP`

### QUADAS-2 trigger heuristics
Prefer QUADAS-2 when any of the following is present:
- publication type suggests validation or evaluation
- design_hint contains terms such as:
  - diagnostic accuracy
  - diagnostic performance
  - index test
  - reference standard
  - sensitivity
  - specificity
- scout metadata or human context identifies the paper as a test-accuracy study

## I/O contract

Appraiser receives a JSON input object:

- `pmid` (string, required if known)
- `full_text_path` (string, required)
- `publication_types` (string[], optional but strongly preferred)
- `design_hint` (string, optional)
- `project_tag` (string, optional)
- `appraisal_datetime` (ISO 8601 string, required)
- `tool_override` (string, optional)

Optional future-safe fields allowed but ignored unless documented.

### Canonical input example

```json
{
  "pmid": "12345678",
  "full_text_path": "workspace/subagents/scout/fulltext/12345678.pdf",
  "publication_types": ["Journal Article", "Validation Study"],
  "design_hint": "diagnostic_accuracy_study",
  "project_tag": "qiastat-me",
  "appraisal_datetime": "2026-04-22T22:30:00+02:00",
  "tool_override": null
}
```

### Canonical output JSON

```json
{
  "status": "ok",
  "appraiser_version": "0.1.0",
  "pmid": "12345678",
  "project_tag": "qiastat-me",
  "appraisal_datetime": "2026-04-22T22:30:00+02:00",
  "full_text_path": "workspace/subagents/scout/fulltext/12345678.pdf",
  "full_text_verification": {
    "text_extracted": true,
    "char_count": 18452,
    "pdf_hash_sha256": "..."
  },
  "tool": {
    "name": "QUADAS-2",
    "tool_version": "2011",
    "selection_basis": "design_hint"
  },
  "risk_of_bias": {
    "patient_selection": {
      "domain_judgment": "low",
      "signalling_questions": []
    },
    "index_test": {
      "domain_judgment": "unclear",
      "signalling_questions": []
    },
    "reference_standard": {
      "domain_judgment": "low",
      "signalling_questions": []
    },
    "flow_and_timing": {
      "domain_judgment": "high",
      "signalling_questions": []
    },
    "overall_risk_of_bias": "high"
  },
  "applicability": {
    "patient_selection": {
      "domain_judgment": "low",
      "signalling_questions": []
    },
    "index_test": {
      "domain_judgment": "low",
      "signalling_questions": []
    },
    "reference_standard": {
      "domain_judgment": "unclear",
      "signalling_questions": []
    },
    "overall_applicability": "unclear"
  },
  "global_judgment": {
    "risk_of_bias": "high",
    "applicability": "unclear"
  },
  "markdown_render_path": "workspace/subagents/appraiser/appraisals/qiastat-me/12345678/appraisal.md"
}
```

### Signalling question object

```json
{
  "id": "PS1",
  "question": "Was a consecutive or random sample of patients enrolled?",
  "answer": "yes",
  "supporting_citation": {
    "verbatim_quote": "Patients were enrolled consecutively from January 2023 to March 2024.",
    "locator": "p.3",
    "citation_verification": "verified"
  },
  "reasoning_note": "Consecutive inclusion is stated explicitly in Methods."
}
```

### Allowed statuses
- `ok`
- `insufficient_information`
- `scanned_pdf_no_text`
- `retracted`
- `tool_not_implemented`
- `citation_unverifiable`
- `design_uncertain`
- `error`

## Runner architecture

Runner architecture is LLM-judgment with deterministic validation.

### Pipeline
1. Read input JSON.
2. Open PDF from `full_text_path`.
3. Extract text with `pypdf`.
4. Verify usable text length.
5. Detect retraction status if available in upstream metadata.
6. Select tool.
7. Build structured prompts by:
   - tool
   - domain
   - signalling question
8. Call LLM through the same OAuth Codex route used by Puka.
9. Require strict JSON output.
10. Validate each quoted citation by exact string match against extracted text.
11. Retry citation generation up to 2 times if quote is not verbatim.
12. If still failing, return `citation_unverifiable`.
13. Persist:
   - `input.json`
   - `appraisal.json`
   - `appraisal.md`
   - `trace.json`

### Dependencies
- `requests`
- `pypdf`

### Model behavior
- temperature: `0`
- JSON mode: required

## Checkpoint interaction

Checkpoint happens in the conversational layer with JC, in Spanish.

Default mode is per-paper.

Before execution, Puka should present:
- paper identity
- confirmed full-text source
- detected or proposed study design
- proposed appraisal tool
- whether tool selection was automatic or overridden

Checkpoint is iterative, not binary.
JC may correct:
- the study design
- the tool choice
- whether the paper should be appraised now or deferred

Batch mode is disabled by default.
Batch appraisal requires explicit JC authorization in the current turn.

## Edge cases

### Full-text inaccessible
Return:
- `status: "insufficient_information"`
- `reason: "full_text_required"`

### Extracted text too short
If extracted text `< 500` characters:
- `status: "insufficient_information"`
- `reason: "full_text_too_short"`

### Scanned PDF without OCR
If PDF is readable as file but yields no usable text:
- `status: "scanned_pdf_no_text"`
- `reason: "scanned_pdf_no_text"`

### Retracted paper
Return:
- `status: "retracted"`

JC may explicitly override and request appraisal despite retraction.

### Tool stub
If selected tool is declared but not implemented in v0.1.0:
- `status: "tool_not_implemented"`
- include `recommended_tool`

### Citation not verifiable
If verbatim quote fails exact-match validation after 2 retries:
- `status: "citation_unverifiable"`

### Design uncertain
If tool cannot be selected confidently from metadata and no valid override exists:
- `status: "design_uncertain"`

## Operational rules

- One paper per run unless JC explicitly authorizes batch mode.
- JSON is the canonical source of truth.
- Markdown is derived from JSON.
- Do not invent quotations, locators, publication details, or figures.
- All supporting citations must be verbatim and page-located.
- In v0.1.0, locator format is page only, for example `p.3`.
- Section-level locators are deferred to v0.2.0.
- QUADAS-2 judgments must include:
  - individual signalling-question answers
  - `domain_judgment` for each risk-of-bias domain
  - `domain_judgment` for each applicability domain
  - overall RoB
  - overall applicability
- Global RoB aggregation rule: any `high` domain yields global `high`; if there is no `high` but at least one `unclear`, global is `unclear`; if all domains are `low`, global is `low`.
- Global applicability aggregation rule: any `high` domain yields global `high`; if there is no `high` but at least one `unclear`, global is `unclear`; if all domains are `low`, global is `low`.
- Retracted status detection in v0.1.0 depends only on upstream metadata. No active external retraction lookup is performed.
- Appraiser may recommend deferral to synthesizer when the user asks for body-of-evidence conclusions.

## Changelog

### 0.1.0
- Initial functional version.
- QUADAS-2 implemented as the only active appraisal tool.
- All other appraisal tools declared as stubs.
- Deterministic citation verification by exact string match.
- Canonical JSON output plus derived Markdown render.
