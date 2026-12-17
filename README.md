# AI Customer Insight Copilot

![Latest development](https://img.shields.io/badge/development-v0.3-blue) ![Status](https://img.shields.io/badge/status-prototype-orange) ![Deployment](https://img.shields.io/badge/deployment-local-green) ![Data](https://img.shields.io/badge/data-synthetic-lightgrey)

An enterprise AI application prototype for customer feedback analysis, business prioritization, and incident investigation in a simulated travel-booking SaaS platform.

The project combines LLM-based analysis, retrieval-augmented generation (RAG), deterministic business rules, human-in-the-loop approval, and agent-based investigation to explore reliable and auditable AI-assisted business workflows.

**Project status:** v0.2 local baseline is archived on `main`. The latest v0.3 development snapshot is available on [`fix/prompt-injection`](https://github.com/Lilica310/ai-customer-insight-copilot/tree/fix/prompt-injection). v0.3 has undergone local functional and security regression testing, but remains unpublished and is not a production release.

## Business Problem

Customer feedback contains unstructured information about software bugs, feature requests, user experience issues, service problems, and operational risks. Manual triage can be slow and inconsistent, while unconstrained LLM decisions may introduce incorrect prioritization, unsupported recommendations, or unauthorized escalation.

The project addresses both feedback processing efficiency and the reliability of AI-assisted decisions.

## Core Capabilities

| Capability | Implementation / development status |
|---|---|
| Feedback classification and prioritization | LLM semantic analysis with JSON Schema |
| Enterprise knowledge retrieval | RAG over a synthetic travel SaaS knowledge base |
| Incident investigation | Knowledge-enabled AI agent |
| Deterministic business validation | Python category-to-team rules before and after human review (v0.3) |
| Human-in-the-loop approval | Conditional routing for High, Unknown, and invalid preliminary results (v0.3) |
| Trust boundary and audit trail | Preliminary analysis retained separately from reviewed decisions; intended downstream data isolation (v0.3) |
| Failure handling | Timeout fallback and prompt-based graceful degradation, partially verified (v0.3) |
| Security regression testing | Prompt injection, review validation, knowledge unavailability and restoration (v0.3) |

## System Architecture

The following diagram illustrates the **intended v0.3 design**, not the exact configuration of the `main` baseline.

```mermaid
flowchart TD
    A[Customer Feedback] --> B[Knowledge Retrieval]
    B --> C[LLM Structured Analysis]
    C --> D[Business Rule Validator]
    D --> E{Review Required?}
    E -->|Valid Medium or Low| F[Standard Output]
    E -->|Invalid / Unknown / High| G[Human Review]
    G -->|Timeout| H[Timeout Output]
    G -->|Confirmed| I[Review Validator]
    I --> J{Review Validation}
    J -->|Invalid| K[Review Failed Output]
    J -->|Valid and High| L[Investigation Agent]
    J -->|Valid and Non-High| M[Reviewed Output]
    N[(Enterprise Knowledge Base)] --> B
    N --> L
    L --> O[High Priority Output]
```

The architecture separates probabilistic AI analysis from deterministic business validation and human-authorized execution. The exported v0.3 snapshot has outstanding configuration discrepancies; see the [development notes](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/workflows/dify/local-v0.3-notes.md) for details.

## Technology Stack

| Layer | Technology |
|---|---|
| Workflow orchestration | Dify |
| Local LLM | Ollama / Qwen3 8B |
| Embedding model | BGE-M3 |
| Knowledge retrieval | RAG and vector search |
| Structured data | JSON Schema |
| Business logic | Python |
| Local deployment | Docker Desktop |
| Version control and documentation | Git, GitHub, Markdown, Mermaid |

The local development environment does not require paid external LLM APIs.

## Security and Reliability

Development tests demonstrated that malicious customer feedback could manipulate preliminary LLM priority. The v0.3 human approval gate is designed to limit the downstream impact of such manipulation rather than eliminate prompt injection.

Python validators check category-to-team consistency before and after human review. Preliminary AI analysis is retained for auditing. Human-reviewed values are intended to control investigation routing and agent inputs.

Fault injection by removing the agent's knowledge binding exposed unsupported technical assumptions and misleading evidence statements. Revised failure-handling instructions improved claim/evidence separation and manual follow-up recommendations. These prompt-based safeguards remain probabilistic.

## Testing and Validation

| Scenario | Observed v0.3 result |
|---|---|
| Normal feature request | Functional pass |
| High-priority payment incident and approved investigation | Functional pass with minor report defects |
| False managerial approval / manipulated priority | Functional pass with approval gate |
| Human correction of manipulated priority | Functional pass |
| Invalid human-reviewed classification | Functional pass |
| Human review timeout | Partial |
| Knowledge binding removed | Partial; improved after remediation |
| Knowledge binding restored | Functional pass with minor report defects |

Some execution traces and actual retrieval tool calls remain unverified. Functional test results do not establish comprehensive security assurance or validate every configuration in the exported draft.

See the [v0.3 security regression record](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/tests/local-regression-v0.3.md) for evidence, defects, and remediation history.

## Development History

| Version | Milestone | Repository location |
|---|---|---|
| v0.1 | Initial feedback analysis and RAG prototype | [Workflow baseline](workflows/dify/app.baseline.yaml) |
| v0.2 | Local migration, classification refinement, regression testing | [Local workflow](workflows/dify/app.local.v0.2.yaml) |
| v0.3 | Human approval, business validation, security hardening, failure handling | [Unpublished development snapshot](https://github.com/Lilica310/ai-customer-insight-copilot/tree/fix/prompt-injection) |

## Project Documentation

### Main branch: baseline and business context

- [Business requirements (Chinese)](docs/requirements/phase-0-brd.md)
- [Architecture documentation](docs/architecture.md)
- [Synthetic knowledge base](knowledge-base/Travel_SaaS_Knowledge_Base.txt)
- [Historical validation record](tests/validation-record.md)
- [v0.2 investigation agent](agents/incident-investigation.v0.2.yaml)
- [v0.2 regression record](tests/local-regression-v0.2.md)
- [Project roadmap](docs/roadmap.md)

### Latest development: v0.3

- [Workflow configuration](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/workflows/dify/app.local.v0.3.yaml)
- [Investigation agent configuration](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/agents/incident-investigation.v0.3.yaml)
- [Agent prompt](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/prompts/incident-investigation.v0.3.md)
- [Configuration review and known defects](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/workflows/dify/local-v0.3-notes.md)
- [Security regression and fault injection tests](https://github.com/Lilica310/ai-customer-insight-copilot/blob/fix/prompt-injection/tests/local-regression-v0.3.md)

## Known Limitations and Next Steps

- Resolve the Workflow publication blocker related to rerank configuration.
- Reconcile exported output names, reviewed-category task binding, review routing condition, and priority option spelling with the intended design.
- Verify timeout output end to end and capture missing routing and retrieval traces.
- Improve report precision, evidence attribution, and deterministic evidence validation.
- Replace the local trusted-developer approval setup with production-grade authorization before any production use.
- Synchronize the latest KB-005 revision and expand automated regression coverage.
- Consider a unified response schema and external API integrations in future iterations.

Sanitized YAML snapshots document historical configurations and require local resource rebinding; direct importability is not guaranteed.

## Project Scope

This is a personal AI application engineering project developed with AI-assisted guidance. All customer feedback, business policies, and incident records are synthetic. The project is not a production deployment and contains no real customer data.
