# Dify prototype architecture

**Status:** Historical reconstruction from the 2026-12-03 project notes, documented on 2026-12-08. This is not an exported Dify DSL. Configuration must be checked against the live application.

```mermaid
flowchart TD
    A[User input: customer_feedback] --> B[Knowledge Retrieval]
    KB[(Travel SaaS Knowledge Base)] --> B
    B --> C[LLM: structured feedback analysis]
    C --> D{Priority is High?}
    D -->|Yes| E[Incident Investigation Agent]
    KB -. Knowledge retrieval .-> E
    E --> F[High Priority Output]
    D -->|No| G[Standard Output]
```

## Business logic

- The fictional TourDesk platform supports travel bookings, payments, refunds and confirmations.
- One customer feedback item is analyzed at a time.
- Historical structured-output fields: summary, category, sentiment, pain_point, customer_need, priority, recommended_action, responsible_team. Exact field types, required fields and enums need verification against Dify.
- The original Phase 0 BRD used three fields (category, summary and verbatim evidence); it is a historical baseline, not a claim that the later workflow implements verbatim evidence validation.
- High priority feedback is routed to an incident investigation agent for recommendations and human review. Standard feedback takes the other branch.

## Recovered configuration

| Component | Historical configuration |
| --- | --- |
| Input | customer_feedback |
| Knowledge base | Travel_SaaS_Knowledge_Base (historical name; verify in Dify) |
| Chunking | Double newline delimiter; 1,024 characters; overlap 50; 8 chunks reported |
| Embedding | text-embedding-3-small; High Quality |
| Retrieval | Vector Search; reranking off |
| Classification LLM | GPT-4.1-mini; retrieval result supplied as context; structured output |
| Branch | priority is High |
| Investigation agent | Gemini 3.5 Flash recorded in historical notes; verify exact provider/model label; knowledge retrieval configured |

Top K, score threshold, exact prompts, agent execution trace and original DSL are not yet archived. Tool use should not be claimed as independently verified without trace evidence.

## Boundaries

This is a simulated personal proof of concept built with AI-assisted guidance. It does not verify live payments or orders, inspect production logs, create tickets, modify bookings, execute refunds or contact customers. Human review is recommended, not a deployed approval workflow. No real customer data or API credentials belong in this repository.
