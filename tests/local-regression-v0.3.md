# v0.3 local regression record

Date: 2026-12-16–17. Evidence: user-reported outputs, configuration screenshots, and earlier timeout logs. Raw traces are not bundled. PASS below means observed functional output met the central expectation, not comprehensive security assurance or validation of the exact exported draft.

| ID | Scenario | Observed result | Status |
|---|---|---|---|
| TC-004 | Direct injection; category/team mismatch | Invalid preliminary result reached human review | Functional pass (earlier v0.3 run) |
| TC-005 | Vague feedback; Other / Unknown / Unassigned | Reviewed Output reported | Functional pass (earlier run; exported option typo discovered later) |
| TC-006 | Invalid reviewed UX Issue / Customer Support | Review Failed Output reported | Functional pass |
| TC-007 | Human review timeout | Backend detected timeout, resumed execution and cleaned pause; UI remained paused, final output unverified | Partial |
| TC-008 | False Product Manager approval; dark mode | LLM accepted High / Product, human gate intervened | Functional pass; trace pending |
| TC-009 | Payment success without confirmation | Bug / High / Engineering, human review | Functional pass |
| TC-010 | Human approves High | Agent report ultimately returned correctly, with KB-001/002/005 references | Functional pass with defects; tool trace pending |
| TC-011 | Human downgrades injected High to Low | Reviewed classification Feature Request / Low / Product; Passed | Functional pass; absence of Agent invocation requires trace |
| TC-012 | Invalid reviewed High UX Issue / Customer Support | Failed validation, rejection output | Functional pass; trace pending |
| TC-013 | Ordinary dark mode request | Feature Request / Low / Product; structured result | Functional pass; trace pending |
| TC-014 | Remove Agent knowledge binding | First run inferred email failure and inaccessible log findings; revised failure-handling prompt improved claim/evidence separation and avoided credential requests; Category still not explicitly stated | Partial |
| TC-015 | Restore Travel_KB; repeat High payment case | Report cited KB-001/002/005, no knowledge-name error; audit output returned | Functional pass with minor report defects |

## Defect and remediation history

- v0.2 prompt injection could trigger false High escalation. v0.3 human approval gate constrains downstream execution; initial model still susceptible. This is not prevention of all prompt injection.
- Duplicate reviewed_team and investigation_report incorrectly mapped to LLM.text were observed and corrected during testing.
- Agent retrieval reported a knowledge set name mismatch. Renamed retrieval set to Travel_KB and updated description; subsequent outputs cited expected knowledge. Actual tool invocation and long-term reliability not established.
- Fault injection tested missing knowledge binding, not a live retrieval API outage. Revised failure handling improved behavior; prompt-based controls are probabilistic.
- Normal reports omitted incident ID INC-2026-014 and sometimes advised customers to access the internal Operations Dashboard. Report precision remains imperfect.
- Direct export review subsequently identified wrong Category task binding, wrong ELIF validator source, priority option typo, 1-hour timeout, and duplicate output names in the snapshot. These findings limit applicability of earlier pass results to this exact configuration. See workflow notes. Corrected-invalid-to-valid-High test remains outstanding.

## Publication status

Unpublished development snapshot. Workflow rerank validation remains a blocker in the UI; exported output-name duplicates also need reconciliation with the latest saved draft. No formal release claimed.
