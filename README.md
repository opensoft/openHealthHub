# openHealthHub

Standalone Rust exchange for clinical and billing workflows, with a separate Frappe administration app. **Phase 1 is an offline contract and compatibility baseline.** Existing openChart and openPractice sites remain directly connected.

| Repository | Contents |
| --- | --- |
| [openHealthHub-spec](https://github.com/opensoft/openHealthHub-spec) | OpenSpec proposal, routing and lifecycle requirements, schemas, pinned source contracts and examples |
| [openHealthHub-code](https://github.com/opensoft/openHealthHub-code) | Rust service and checker, Frappe app, verification tools and operator package |
| openHealthHub | Project manifest, pinned components, qualification instructions and evidence |

## Phase 2 · private operations rehearsal

Use the pinned [014 procedure](spec/specs/014-exchange-operations/quickstart.md),
[operator guide](code/operations/operator.md) and
[package instructions](code/README.md#private-operations-package).
The offline checker exercises contracts. Installed qualification requires
two synthetic tenants, a direct control and pinned private peer inputs.
The [evidence matrix](spec/specs/014-exchange-operations/matrix.md) identifies
the observation for each requirement. Check the [results](spec/specs/014-exchange-operations/evidence.md)
and [owner record](spec/openspec/changes/verify-exchange-operations/decision.md)
for exact revisions and limitations.

After all entry gates and independent approval checks, run the following
from the clean 0.14.0 release directory with the declared prerequisites.

`python3 -IB intake.py "$PEERS" < approval.json`

This exercise supplies no site acceptance or deployment permission.
OpenEMR 8.6.0 remains ineligible. Leave QA, real sites and billing unchanged.

## Reproduce Phase 1

Use a fresh directory with Git, Python 3.12-3.14, Rust and Cargo. The tested environment used Python 3.14 and Rust 1.93.0. Use an isolated Python environment. The commands below assume PowerShell and GitHub access to the two private components. Network access is only needed to acquire inputs.

```powershell
git clone --recurse-submodules https://github.com/opensoft/openHealthHub.git
Set-Location openHealthHub
python -m venv ../hub-env
$py = (Resolve-Path ../hub-env/Scripts/python.exe).Path
& $py -m pip install -r code/requirements-test.txt
$peers = New-Item -ItemType Directory ../hub-peers -ErrorAction Stop
$lock = Get-Content spec/contracts/upstreams.lock.json -Raw | ConvertFrom-Json
foreach ($peer in 'openChart','openPractice') {
    $dir = Join-Path $peers.FullName $peer
    git clone --no-checkout "https://github.com/opensoft/$peer.git" $dir
    git -C $dir checkout --detach $lock.$peer.root
    git -C $dir submodule update --init -- code spec
}
cargo build --manifest-path code/Cargo.toml --locked
cargo test --manifest-path code/Cargo.toml --locked
& $py -B code/tests/qualify.py --peers $peers.FullName --contracts spec/contracts --profile code/target/debug/openhealthhub-profile.exe
```

On Unix use the environment's bin/python and omit the executable extension. If using a custom Cargo target directory, pass its built binary. The driver exports committed upstream files and uses temporary databases and loopback only. It rejects checkout drift. Inspect [the recorded results](phase1.md) before advancing either pin.

## The lockstep invariant

Advance each component gitlink, its commit and sorted tree digest in contracts, and any workflow references together. Follow [the assembly instructions](AGENTS-shape.md). From the root, run:

```text
python scripts/validate-repository-naming.py --project project.yaml
python scripts/validate-manifest.py
python scripts/validate-pins.py
```

The gate covers repository structure. Run OpenSpec validation and the compatibility tests separately. Private submodule CI requires an authorized read-only credential for both components. Never commit authentication material.

## Operating boundary

Do not point these tests at live sites. No route change is implied by an assembly update. The service operates independently of the Frappe administration interface. The synthetic pilot uses isolated openChart and openPractice sites. A deployment and any change to shared billing require a separate decision.

## Spec Kit and OpenSpec

[Constitution 1.0.0](.specify/memory/constitution.md) · [Feature 001](spec/specs/001-exchange-foundation/spec.md) · [Review packet](phase1-review.md)

Brett Heap ratified A, B and C on 2026-12-13. The [decision record](spec/openspec/changes/define-exchange-baseline/owner-ratification.md)
limits the exception to the offline Phase 1 baseline. Phase 2 has separate feature decisions. For precise selection
use the [feature quickstart](spec/specs/001-exchange-foundation/quickstart.md).
The assembly contains a pinned Spec Kit core, project templates and the
constitution. Select the feature under the spec component. Install no global
hooks. See [AGENTS.md](AGENTS.md) for the shared protocol entry points.

Use the OpenSpec validator in a verified checkout of
[openxFactory at 0d09ba7](https://github.com/opensoft/openxFactory/tree/0d09ba75110c7cb69ff273926ea4de66b6beb5e0).
Run the following on a POSIX runner with Python, Git, Node and npm from the
assembly with the checkout next to it. This validates the entire spec component
against the 1.12.0 package and locked dependency graph. Windows can use a
disposable container with the same validator inputs.

```text
python3 ../openxFactory/scripts/validate-openspec-cli-pin.py --repo ./spec --all --strict
python3 scripts/check-phase1.py
```

The second command checks local links, core digests, file references and task
coverage. Separately compare the stories, requirements, plan, tasks and
constitution using the Spec Kit analyze skill. Report ambiguous language,
duplicate requirements, missing coverage, inconsistent decisions and conflicts.
Require a new analysis after material changes. Review and record any exceptions
before advancement. Do not conflate documentary coverage with live proof.
