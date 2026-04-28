# CHANGELOG

## 0.1.0
- Initial functional version.
- QUADAS-2 declared as the only active appraisal tool.
- RoB-2, ROBINS-I, AMSTAR-2, PROBAST, and CASP declared as stubs that return `tool_not_implemented`.
- Canonical JSON appraisal contract defined as source of truth.
- Derived Markdown render defined as human-facing output.
- Deterministic verbatim citation validation with retry limit of 2 defined in runner architecture.
- GRADE explicitly excluded from appraiser and reserved for synthesizer.
