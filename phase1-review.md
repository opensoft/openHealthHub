# Feature 001 review packet

**Disposition** Brett Heap approved A, B and C on 2026-12-13. The one-time
exception accepts this offline baseline. It grants no site access or Phase 2 implementation authority.

## Ratified baseline

- [Constitution 1.0.0](.specify/memory/constitution.md) and the [project workflow](AGENTS.md).
- [OpenSpec baseline](spec/openspec/changes/define-exchange-baseline/proposal.md) and its [owner decision record](spec/openspec/changes/define-exchange-baseline/owner-ratification.md).
- [Feature specification](spec/specs/001-exchange-foundation/spec.md), [clarifications](spec/specs/001-exchange-foundation/clarifications.md),
  [plan](spec/specs/001-exchange-foundation/plan.md), [tasks](spec/specs/001-exchange-foundation/tasks.md) and [traceability](spec/specs/001-exchange-foundation/traceability.md).
- [Original implementation](https://github.com/opensoft/openHealthHub-code/commit/e6c68528abd8e6371f6c588c86e3baa928c9d0c8) and [new test evidence](spec/specs/001-exchange-foundation/evidence.md).

## Consistency and review checklist

Use the exact root and spec commits. The gitlink, component pin file and
component tree digest must agree. The code stays at e6c6852. Resolve core
templates against the committed manifest and keep feature selection local.
The structural check reproduced the following trace.

| Key | Tasks | Evidence |
| --- | --- | --- |
| FR-001 | T001, T003, T005 | Native and assembly pins |
| FR-002 | T002, T003, T004, T005 | Isolated synthetic peers |
| FR-003 | T007 | Signed read and negative finality |
| FR-004 | T008, T009 | Exact predecessor and prior hold |
| FR-005 | T008, T009 | Withdrawal and stale-read refusal |
| FR-006 | T010 | Duplicate handling and conflict refusal |
| FR-007 | T011 | Closed notifications |
| FR-008 | T012, T013 | Authority snapshot and receipt binding |
| FR-009 | T013 | Distinct unresolved dispositions |
| FR-010 | T006, T013 | Independent link schema and scope |
| SC-001 | T007, T009, T010 | Three receipts per pair and zero pending deliveries |
| SC-002 | T011, T012, T013 | Invalid evidence and unresolved states |
| SC-003 | T005, T014 | 4 Rust, 45 native and 8 comparison tests |

## Limits of the evidence

The global workflow and bootstrap files were absent from the Windows profile.
The available engineering flow document is marked draft. This packet follows
the installed Spec Kit skills, the checksum-verified core from openChart, the
project shape, the pinned OpenSpec validator and the existing application
contracts. Recheck any additional host-specific rules before claiming full
process compliance. No historical test-first or independent review evidence
was recovered.

The owner accepted the missing historical sequence for 001 only. GitHub review
and admission remain independent checks. The unbuilt service still needs its
own proposal, test-first implementation and fresh validation. Preserve the
native contract and code pins. Any site change requires a separate decision.
