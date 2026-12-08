# Validation record

Recovered on 2026-12-08 from historical project notes. No new test was executed for this archive. Original inputs, complete raw outputs and execution traces still need to be collected from Dify or reproduced.

## Reported end-to-end cases (2026-12-03)

| ID | Scenario (paraphrased) | Reported observed outcome | Evidence status |
| --- | --- | --- | --- |
| E2E-01 | Great Ocean Road payment succeeds but confirmation is missing; repeated three times; manual booking reported | Bug; High priority; Engineering; known incident INC-2026-014; human review and reconciliation recommendations | Historical pass reported; raw input/output pending |
| E2E-02 | Dark mode requested for booking dashboard | Feature Request; Low priority; Product; standard output branch | Historical pass reported; raw input/output pending |

The historical retrieval test reported KB-002 as top match with score 0.7417108. This is a single observation, not a calibrated relevance metric.

## Historical token observations

| Model / output mode | Reported tokens |
| --- | ---: |
| GPT-5 / ordinary text | 1,339 |
| GPT-4.1-mini / ordinary text | 421 |
| GPT-4.1-mini / structured output | 547 |

These limited observations do not establish equivalent quality, cost savings across workloads, or production performance.

## Planned regression coverage

The original five smoke cases and additional review exercise are retained in [the Phase 0 BRD](../docs/requirements/phase-0-brd.md). Their execution status is not recovered. Add new cases for missing details, duplicate-charge risk, unsupported claims, conflicting requests, retrieval misses, invalid JSON and prompt injection. Record model, prompt version, input, expected result, actual result, date and pass/fail for each run. Formal UAT and automated evaluation have not been performed.
