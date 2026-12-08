# Project roadmap

## Current baseline (documentation recovery, December 2026)

- [x] Original business requirements archived
- [x] Fictional knowledge base archived
- [x] Dify workflow architecture reconstructed from history
- [x] Historical testing observations documented
- [ ] Export and sanitize the real Dify DSL; verify model and node settings
- [ ] Archive the actual prompts and JSON Schema
- [ ] Capture reproducible demonstration inputs, outputs and execution traces
- [ ] Run and document regression tests

## Next iterations (proposed, not implemented)

1. Establish deterministic validation and escalation rules, improve missing-information handling and add traceability checks.
2. Add mock booking/payment APIs and explicit error handling, using synthetic data.
3. Explore n8n for webhook and cross-system integration while retaining Dify for AI orchestration.
4. Introduce structured logs, evaluation datasets and human review workflows.
5. Extend with Python where useful, rather than rewriting the low-code prototype solely for portfolio appearance.

No paid external LLM API is required by this plan. Implementation decisions remain subject to review.
