<!--
Sync impact report (2026-12-13)
Initial proposal for 1.0.0. No earlier constitution or amendments.
Introduces principles I-V, technical boundaries, delivery and governance.
All five core templates retained unchanged. Project task and plan overrides add
traceability, gates and mandatory evidence. No local command templates or hooks.
See AGENTS.md and spec/specs/001-exchange-foundation for the adoption record.
Owner and ratification date intentionally absent until an actual decision.
-->

# openHealthHub Constitution

**Proposed version 1.0.0** · Prepared 2026-12-13 · Owner ratification pending.

This draft is the comparison standard for the retrospective. Its publication
does not record consent. Initial adoption would establish the first major version.

## Core Principles

### I. Explicit authority and isolation

Each new implementation MUST trace to a ratified OpenSpec scope and a selected
Spec Kit feature. Only an explicit site decision may change live routing.
Offline qualification MUST use generated identities, synthetic data, isolated
ledgers and loopback transport. No live secrets, patient details or raw clinical
payloads may appear in fixtures, logs, administration or review evidence.

### II. Source and recipient responsibility

A chart source MUST own clinical assertion, confirmation, finality and lineage.
The practice MUST own review, release, holds and previously submitted evidence.
The exchange MUST NOT assert a diagnosis, create a charge, submit a claim or
alter submitted work. Acknowledging delivery confers no clinical authority.

### III. Independent, versioned contracts

Participants MUST pin each schema and mapping independently. A mismatch MUST
fail closed. Notifications MUST carry references only. A fresh facts read MUST
check the patient link, permission and exact versions before release. Clinical
facts 2.0 and patient-link 1.0 remain distinct. Never reopen retired clinical
1.0 admission or silently substitute mock data for an authorized live read.

### IV. Delivery and authorization

Any running exchange MUST verify the tenant, source, destination, purpose, link
and current grant on each operation. Administrative availability cannot grant
access. A scoped retry MUST retain its identity and produce no duplicate effect.
Hold uncertain outcomes and reconcile them before release. A revoked link may
permit only independently authorized historical withdrawals. A pause blocks all
delivery. A fixture snapshot is never proof of current authority.

### V. Evidence before advancement

For new implementation, write executable acceptance tests first, record the
expected failure and then show the passing result. Every requirement MUST map
to a task and a verifiable check. Preserve commands, inputs, results and limits.
Keep offline evidence, hosted validation and site acceptance distinct. Replayed
tests cannot recreate a missing historical review or pre-implementation gate.

## Technical boundaries

Use Rust for the independent exchange and a separate Frappe administration app.
Design around durable storage and scoped identities. Keep existing peer contracts
and direct delivery available during pilots. Do not require a JVM. Production
persistence and a live management plane are outside feature 001.

## Delivery and quality gates

Select the ratified scope, decompose by feature, specify, clarify, plan, create
tasks and run read-only analysis before implementation. Then test, implement,
validate, review and record admission. Preserve the specification and code
commits together in the assembly with verified tree digests. Archive only
accepted, completed OpenSpec scope. Track deferred work explicitly.

## Governance

The project owner adopts or rejects the exact proposed revision and records
the effective date. Amendments require an OpenSpec change, impact review,
template check and an explicit owner decision. Use a major version for removed
or incompatible principles, a minor for new obligations and a patch for
clarification. Review each feature against all applicable principles before
and after design. Record a conflict for resolution before advancing. An
exception must state its scope and authorizer and cannot grant site access.

**Version** 1.0.0 proposed | **Ratified** Pending | **Last amended** None
