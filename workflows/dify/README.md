# Dify baseline snapshot (v0.1)

Extracted from the original application package exported on 2026-12-08. The original `.ifpkg` is retained separately in private storage. The public `app.baseline.yaml` is a documentation snapshot, not a validated importable application package. Knowledge-base references were replaced with placeholders; the original prompts, schema, models and business logic are unchanged. Rebind both the retrieval node and agent knowledge base in Dify and configure required plugins and credentials before running. The package manifest was not copied because it describes the unmodified package.

Known defect: the LLM system prompt lists eight categories, but the configured JSON Schema allows five. Do not treat this baseline as the fixed version. Align the prompt with the schema and KB-004 in a separate change; reconcile priority criteria with KB-005 and verify against regression tests. No new runtime tests were performed during extraction.

The prompt and schema are also extracted into separate files for review. They reflect the original configuration, not proposed fixes.
