"""Read-only mechanical trace checks for the retrospective. Semantic review is separate."""
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FEATURE = ROOT / "spec/specs/001-exchange-foundation"
CHANGE = ROOT / "spec/openspec/changes/define-exchange-baseline"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(file):
    return file.read_text(encoding="utf-8")


def local_path(base, target):
    path = (base / target).resolve()
    require(path.is_relative_to(ROOT) and path.exists(), f"missing or external path {target}")
    return path


def main():
    manifest = json.loads(read(ROOT / ".specify/integrations/speckit.manifest.json"))
    require(len(manifest["files"]) == 10, "unexpected Spec Kit core size")
    for path, expected in manifest["files"].items():
        require(sha256(local_path(ROOT, path).read_bytes()).hexdigest() == expected, f"drift {path}")
    for base, names in (
        (FEATURE, ["spec", "plan", "tasks", "data-model", "research", "quickstart", "contracts/profile",
                   "clarifications", "checklists/requirements", "evidence", "traceability"]),
        (CHANGE, ["proposal", "design", "tasks", "owner-ratification",
                  "specs/exchange-routing/spec", "specs/ehr2-compatibility/spec"]),
        (ROOT, [".specify/memory/constitution"]),
    ):
        for name in names:
            file = base / (name + ".md")
            body = read(file)
            require(body.strip() and not re.search(r"\b(TODO|TBD|FIXME|NEEDS CLARIFICATION)\b", body),
                    f"incomplete {file}")
            for target in re.findall(r"\]\(([^)]+)\)", body):
                if not target.startswith(("https://", "#")):
                    local_path(file.parent, target.split("#")[0])
    spec = read(FEATURE / "spec.md")
    keys = re.findall(r"^- \*\*((?:FR|SC)-\d{3})\*\*", spec, re.M)
    expected = {f"FR-{i:03}" for i in range(1, 11)} | {f"SC-{i:03}" for i in range(1, 4)}
    require(len(keys) == len(expected) and set(keys) == expected, "missing or duplicate FR/SC")
    mapping = {k: [] for k in keys}
    story = None
    count = 0
    stories = set()
    for line in read(FEATURE / "tasks.md").splitlines():
        if line.startswith("## "):
            match = re.match(r"## User Story (\d+) ", line)
            story = f"US{match[1]}" if match else None
        if not line.startswith("- ["):
            continue
        count += 1
        m = re.fullmatch(r"- \[x\] (T\d{3}) (?:\[P\] )?(?:\[(US\d+)\] )?(.+)", line)
        require(m and m[1] == f"T{count:03}" and m[2] == story, f"invalid task {line}")
        if story:
            stories.add(story)
        paths = re.findall(r"\x60([^\x60]+)\x60", m[3])
        require(paths, f"task lacks a file {m[1]}")
        for path in paths:
            local_path(ROOT, path)
        refs = re.findall(r"\b(?:FR|SC)-\d{3}\b", m[3])
        require(refs and set(refs) <= expected, f"unmapped task {line}")
        for key in refs:
            mapping[key].append(m[1])
    require(stories == {"US1", "US2", "US3"} and count == 14, "missing story or task")
    for key, tasks in mapping.items():
        require(tasks, f"uncovered {key}")
        print(key, *tasks)
    print(f"{len(keys)} covered FR/SC, {count} mapped tasks, {len(stories)} stories, 10 core files verified")


if __name__ == "__main__":
    main()
