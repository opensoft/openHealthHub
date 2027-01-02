Read AGENTS-shape.md first — the rules of this repository's shape.

This is the assembly root of **openHealthHub** (`openhealthhub`): the repository an
engineer clones. It holds `project.yaml`, the pins and the gate, and it mounts
the two legs.

| role | repository | path |
|---|---|---|
| assembly | `opensoft/openHealthHub` | `.` |
| spec | `opensoft/openHealthHub-spec` | `spec/` |
| code | `opensoft/openHealthHub-code` | `code/` |

Everything below this line is openHealthHub's own. The shape wrote the block above
once and does not pin this file, so how this project is built, tested, reviewed
and released belongs here and nothing upstream will overwrite it.

<!-- OPENSPEC-SPECKIT-GLOBAL:START -->
## Shared OpenSpec and Spec Kit protocol

Use the shared sources when installed on the operator's host.

- `$HOME/.agents/AGENTS.md`
- `$HOME/.agents/protocols/openspec-speckit-workflow.md`
- `$HOME/.agents/protocols/project-agent-bootstrap.md`

Use the assembly instructions for paths and commands. The codeXfactory
engineering flow distinguishes specification, clarification, planning, tasks,
read-only analysis, implementation, validation, review and admission.
<!-- OPENSPEC-SPECKIT-GLOBAL:END -->

## Project workflow

Read the [constitution](.specify/memory/constitution.md) and its recorded
status before starting. For a new change, propose the OpenSpec scope and
obtain the owner's decision before implementation. Keep the change under
`spec/openspec/changes`. Never sign as an owner, archive partial scope or infer
adoption from a commit, successful check or permission to prepare a backfill.

Select a single feature in a separate assembly worktree, with its matching
spec checkout. Set both SPECIFY_FEATURE and SPECIFY_FEATURE_DIRECTORY explicitly.
Use the exact directory under `spec/specs`. Do not infer it from the highest
number. Keep local feature selection and credentials out of version control.
Do not create a second top-level specs tree.

For each new feature, run the host Spec Kit specify, clarify, plan and tasks
skills in order. Use the [assembly core](.specify/README.md), the feature
templates and project overrides. Preserve source links, decisions, real paths,
measurable outcomes and negative tests. Perform read-only Spec Kit analysis
on the complete artifact set and address conflicts before implementation.
Record results separately from the analysis operation. Retain test evidence,
branch review and admission status. Update the assembly’s component pins in
one commit. The offline reference feature cannot authorize live activity.

The original 001 work predates these records. See the [recorded owner decisions](spec/openspec/changes/define-exchange-baseline/owner-ratification.md).
Do not use this historical ordering as a precedent. Do not change existing
clinical routes, access, approvals or deployment settings as part of the
documentation workflow.

<!-- SPECKIT START -->
Feature 002 follows [the route authorization plan](spec/specs/002-route-authorization/plan.md).
Feature 003 follows [the durable delivery plan](spec/specs/003-durable-delivery/plan.md).
Feature 004 follows [the exchange API plan](spec/specs/004-exchange-api/plan.md).
Feature 005 follows [the exchange administration plan](spec/specs/005-exchange-administration/plan.md).
Feature 006 follows [the OpenEMR assessment plan](spec/specs/006-openemr-read-assessment/plan.md).
Feature 007 follows [the Frappe integration plan](spec/specs/007-frappe-integration/plan.md).
Feature 008 follows [the administration screen plan](spec/specs/008-frappe-administration-screen/plan.md).
Feature 009 follows [the participant opt-in plan](spec/specs/009-participant-opt-in/plan.md).
Feature 010 follows [the installed peer exchange plan](spec/specs/010-installed-peer-exchange/plan.md).
Feature 011 follows [the recovery plan](spec/specs/011-exchange-recovery/plan.md).
Feature 012 follows [the offline distribution plan](spec/specs/012-exchange-package/plan.md).
Feature 013 follows [the upgrade and rollback plan](spec/specs/013-exchange-upgrades/plan.md).
Feature 014 follows [the operator acceptance plan](spec/specs/014-exchange-operations/plan.md).
Feature 015 follows [the persistent deployment plan](spec/specs/015-persistent-deployment-profile/plan.md).
Feature 016 follows [the current peer qualification plan](spec/specs/016-current-peer-qualification/plan.md).
The 016 Integration Preview follows [the ratified preview plan](spec/specs/016-current-peer-qualification/preview/plan.md).
<!-- SPECKIT END -->
