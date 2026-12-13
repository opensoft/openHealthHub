# openHealthHub

Standalone Rust exchange for clinical and billing workflows, with a separate Frappe administration app planned. **Phase 1 is an offline contract and compatibility baseline.** Existing openChart and openPractice sites remain directly connected.

| Repository | Contents |
| --- | --- |
| [openHealthHub-spec](https://github.com/opensoft/openHealthHub-spec) | OpenSpec proposal, routing and lifecycle requirements, schemas, pinned source contracts and examples |
| [openHealthHub-code](https://github.com/opensoft/openHealthHub-code) | Rust evidence checker, reference comparison and test driver |
| openHealthHub | Project manifest, pinned components, qualification instructions and evidence |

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

Do not point these tests at live sites. No route change is implied by an assembly update. The planned service must operate independently of the Frappe administration interface. The first pilot uses isolated openChart and openPractice sites. A later read-only OpenEMR connector must establish its own source identity and evidence limitations. A deployment and any change to shared billing require a separate decision.
