# Local migration baseline v0.2 — 2026-12-09

This snapshot was extracted from the latest local `.ifpkg` export. The original package manifest size and SHA-256 matched. The original package is not included; retain it privately. The YAML has only environment-specific knowledge references replaced with placeholders. It is documentation/source for review, not a verified import-ready app. Restore or rebind both workflow and roster-agent knowledge references for the target instance before importing; a new package manifest may be needed. The separate agent YAML is an extracted configuration reference, not a standalone import package.

## Environment
- Dify 1.20.0, self-hosted via Docker Desktop on macOS; Ollama running on macOS.
- Ollama plugin 1.0.4, Qwen3:8B for classification and investigation, BGE-M3 for knowledge indexing.
- LLM temperature 0.7; roster agent temperature 0.2. Workflow retrieval Top K 4, reranking disabled. Agent retrieval Top K 4, weighted-score reranking enabled (vector 1, keyword 0; no external reranking model configured).
- Agent configuration is embedded in the app export under `agent_packages.agent_1`; no separate assets are listed in the manifest.
- No environment variables or agent secret references are populated in this export.

## Scope and limitations
- This is a pre-security-hardening baseline, not a release or a fixed security version.
- The latest knowledge-base TXT was not supplied with this export. Do not assume the repository's older KB is identical to the indexed local version. Add a verified copy separately.
- Preserve all v0.1 baseline files. No runtime database, private `.ifpkg`, `.env`, or model weights should be committed.
- Import of the sanitized YAML has not been tested. The user's original local workflow ran the cases summarized in `tests/local-regression-v0.2.md`.
