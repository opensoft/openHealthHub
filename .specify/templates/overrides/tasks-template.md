# Tasks for [feature]

**Input** [feature specification, plan and approved change]
**Paths** Use assembly-relative paths. Write one independently checkable action per line.

## Setup

- [ ] T001 Verify the approved source revision and scope in [decision file] [FR-001]

## Foundation

- [ ] T002 Check constitution, contract pins and isolation in [file] [FR-001]

## User Story 1 (P1)

**Independent test** [observable outcome and path]

- [ ] T003 [US1] Write a failing acceptance test in [test file] [FR-001, SC-001]
- [ ] T004 [US1] Implement the bounded behavior in [source file] [FR-001, SC-001]

Repeat for each story in priority order. Mark independent work on separate files
with [P] before the story label. Include required checks for prohibited outcomes.

## Verification

- [ ] T005 Record exact inputs, passing outputs, review and remaining limits in [file] [SC-001]

## Dependencies and opportunities to parallelize

[Describe ordering, independent tasks and smallest independently testable increment.]
