# AI Customer Insight Copilot

![Version](https://img.shields.io/badge/version-v0.3-blue)
![Status](https://img.shields.io/badge/status-development-orange)
![Deployment](https://img.shields.io/badge/deployment-local-green)
![Data](https://img.shields.io/badge/data-synthetic-lightgrey)

## Project Overview

An enterprise AI application prototype designed to automate customer feedback analysis, business prioritization, and incident investigation for a simulated travel-booking SaaS platform.

The project combines large language models, retrieval-augmented generation (RAG), deterministic business rules, human-in-the-loop approval, and agent-based investigation. Its primary objective is to explore how AI capabilities can be integrated into reliable, controllable, and auditable business workflows.

**Current development version:** v0.3  
**Status:** Locally tested development snapshot. Formal publication remains blocked by outstanding configuration issues.

## Business Problem

Customer feedback often contains unstructured information about software bugs, feature requests, user experience issues, service problems, customer needs, and operational risks.

Manual classification can be time-consuming and inconsistent. However, allowing an LLM to independently make business decisions introduces additional risks, including incorrect prioritization, prompt injection, unsupported recommendations, and unauthorized escalation.

This project addresses both feedback processing efficiency and the reliability of AI-assisted business decisions.

## Core Capabilities

| Capability | Implementation |
|---|---|
| Feedback Analysis | LLM-based semantic analysis |
| Structured Output | JSON Schema |
| Enterprise Knowledge Retrieval | RAG |
| Business Rule Validation | Python |
| Human-in-the-loop | Human review workflow |
| Approval Gate | Conditional execution routing |
| Post-review Validation | Deterministic Python rules |
| Incident Investigation | Knowledge-enabled AI Agent |
| Trust Boundary | Separation of preliminary and reviewed data (intended; see configuration notes) |
| Failure Handling | Prompt-based graceful degradation |
| Audit Trail | Preliminary analysis and human review records |
| Version Control | Git and GitHub |

## System Architecture

The following diagram represents the intended v0.3 architecture.

```mermaid
flowchart TD
    A[Customer Feedback] --> B[Knowledge Retrieval]
    B --> C[LLM Structured Analysis]
    C --> D[Business Rule Validator]
    D --> E{Review Required?}
    E -->|No| F[Standard Output]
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

The architecture separates probabilistic AI analysis from deterministic business validation and human-authorized execution. Outstanding configuration discrepancies in the exported snapshot are documented in the [v0.3 workflow notes](workflows/dify/local-v0.3-notes.md).

## Technology Stack

| Layer | Technology |
|---|---|
| Workflow Orchestration | Dify |
| Local LLM | Ollama / Qwen3 8B |
| Embedding Model | BGE-M3 |
| Knowledge Retrieval | RAG and vector search |
| Structured Data | JSON Schema |
| Business Logic | Python |
| Deployment | Docker Desktop |
| Version Control | Git and GitHub |
| Documentation | Markdown and Mermaid |

The current local development environment does not require paid external LLM APIs.

## Security and Reliability

### Deterministic Business Validation

Python validators enforce predefined relationships between feedback categories and responsible business teams. Validation is performed both before and after human review.

### Human Approval Gate

High-priority, uncertain, or invalid preliminary classifications are routed to human review. The intended design requires a valid human-reviewed High classification before the investigation agent can execute.

### Prompt Injection Mitigation

Security testing demonstrated that malicious customer feedback could manipulate preliminary LLM prioritization. The human approval gate limits the downstream impact of incorrect classifications. This mechanism mitigates selected execution risks rather than eliminating prompt injection vulnerabilities.

### Trust Boundary

Preliminary AI analysis is retained for auditing, while human-reviewed classifications are intended to control downstream investigation.

### Graceful Degradation

Fault injection testing was conducted by temporarily removing the agent's knowledge retrieval capability. Failure-handling instructions were refined to improve:

- Transparency about unavailable evidence
- Separation of customer claims and verified facts
- Handling of missing information
- Recommendations for authorized manual investigation

These prompt-based controls remain probabilistic.

## Testing and Validation

Testing covers both normal business scenarios and abnormal execution paths.

| Test Scenario | Observed Result |
|---|---|
| Normal feature request | Functional pass |
| High-priority payment incident | Functional pass |
| False managerial approval injection | Functional pass with approval gate |
| Human correction of manipulated priority | Functional pass |
| Invalid human-reviewed classification | Functional pass |
| Human review timeout | Partial |
| Knowledge retrieval unavailable | Partial, improved after remediation |
| Knowledge restoration regression | Functional pass with minor defects |

Some execution traces remain unverified. Functional results do not establish comprehensive security assurance or validate every configuration in the exported snapshot. Detailed evidence and limitations are available in the test records.

## Version History

| Version | Development Milestone |
|---|---|
| v0.1 | Initial feedback analysis and RAG prototype |
| v0.2 | Local migration, structured analysis refinement, and regression testing |
| v0.3 | Human approval, business validation, security hardening, and failure handling (unpublished development snapshot) |

## Repository Structure

```text
ai-customer-insight-copilot/
├── agents/
├── docs/
├── knowledge-base/
├── prompts/
├── schemas/
├── tests/
├── workflows/
│   └── dify/
└── README.md
```

## Project Documentation

### Business and Architecture

- [Business Requirements (Chinese)](docs/requirements/phase-0-brd.md)
- [Architecture Documentation](docs/architecture.md)
- [Synthetic Knowledge Base](knowledge-base/Travel_SaaS_Knowledge_Base.txt)
- [Project Roadmap](docs/roadmap.md)

### Workflow and Agent Configuration

- [v0.1 Workflow Baseline](workflows/dify/app.baseline.yaml)
- [v0.2 Local Workflow](workflows/dify/app.local.v0.2.yaml)
- [v0.3 Development Workflow](workflows/dify/app.local.v0.3.yaml)
- [v0.3 Investigation Agent](agents/incident-investigation.v0.3.yaml)
- [v0.3 Agent Prompt](prompts/incident-investigation.v0.3.md)
- [v0.3 Configuration Notes](workflows/dify/local-v0.3-notes.md)

### Testing

- [Historical Validation Record](tests/validation-record.md)
- [v0.2 Regression Testing](tests/local-regression-v0.2.md)
- [v0.3 Security Regression Testing](tests/local-regression-v0.3.md)

## Known Limitations

- Workflow publication remains blocked by retrieval configuration validation.
- Exported configuration discrepancies require reconciliation, including the reviewed category binding, review routing condition, priority option spelling, and output names.
- Human review timeout behavior is not fully verified end to end.
- Knowledge retrieval tool execution requires additional trace evidence.
- Agent-generated reports may omit incident identifiers or contain imprecise recommendations.
- Prompt-level controls cannot guarantee deterministic output safety.
- Human review currently uses a trusted local developer setup, not production-grade reviewer authorization.
- Sanitized configuration snapshots require local resource rebinding and are not guaranteed to be directly importable.
- The latest KB-005 revision has not yet been synchronized with the repository.

## Future Improvements

- Resolve outstanding publication blockers
- Introduce a unified application response schema
- Add automated regression tests
- Improve observability and execution tracing
- Integrate external APIs and business systems
- Strengthen authorization and deterministic evidence validation

## Project Scope

This is a personal AI application engineering project developed with AI-assisted guidance. All customer feedback, business policies, and incident records are synthetic. The project is not a production deployment and does not contain real customer data.
