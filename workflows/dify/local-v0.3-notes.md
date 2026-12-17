# v0.3 development snapshot — 2026-12-17

**Status: unpublished development snapshot; not a release candidate.**

## Scope

Human review for invalid, Unknown or High preliminary results; category/team validation before and after review; reviewed High route to an investigation agent; audit outputs; timeout fallback; prompt-level trust boundaries and failure handling. Local Ollama qwen3:8b and bge-m3. Agent retrieval set Travel_KB, weighted score 1/0, top K 4. The standalone agent export and embedded agent both contain the updated failure-handling prompt.

## Export and privacy

Source: the two user-exported .ifpkg packages; archive SHA-256 checks matched their manifests. YAML references to local datasets and agent knowledge sets were replaced with explicit rebind placeholders. Internal graph identifiers are retained for reference integrity. No populated environment secret references, model credential references or obvious plaintext API credentials were observed in these exports; this is not a comprehensive security audit. Raw packages remain private and are not included here. These YAML files are documentation snapshots, not guaranteed importable DSL/packages. The actual dataset contents are not bundled. Latest KB-005 changes still need separate synchronization with the repository.

## Findings from direct YAML inspection

- Output variable names remain duplicated across mutually exclusive end nodes in this export, although a later UI screenshot showed that warning resolved. Cause of discrepancy is unconfirmed. Export does not establish the latest draft state.
- Workflow Knowledge Retrieval uses `reranking_enable: false` but `reranking_mode: reranking_model` with no configured model. UI reported a missing rerank model; exact validator cause not independently verified. Publication remains blocked.
- Agent task and agent job workflow prompt bind **Category to reviewed_priority** instead of reviewed_category. The previous-node output references also omit reviewed_category. Correct in Dify, not by silently editing this historical snapshot.
- Review routing ELIF checks the initial Business Rule Validator rather than the Review Validator. This can incorrectly prevent Agent execution when an initially invalid classification is corrected to valid High. First IF still blocks invalid reviews. Rebind and test corrected High after initially invalid result.
- Human Input priority option `Unknow` differs from schema value `Unknown`.
- Human Input timeout is 1 hour (test setting); intended final operational duration not confirmed.
- High Priority Output investigation_report correctly references Agent.text; eight fields present.
- Human review recipient is Initiator only: local trusted-developer test setup, not production authorization.

## Release gate

Do not tag a formal release or close issues as fully resolved on the strength of this snapshot. Re-export after checking saved draft state and correcting outstanding configuration defects; validate publish and affected routes. No business logic was silently changed in this archive. Actual retrieval tool calls and selected routing evidence remain incompletely verified. See tests/local-regression-v0.3.md.
