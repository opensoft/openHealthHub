"""Check assembly-specific Spec Kit paths with only disposable templates and data."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FEATURE = "002-review-probe"
SELECTED = f"spec/specs/{FEATURE}"
BASH = os.environ.get("SPEC_KIT_BASH", "bash" if sys.platform != "win32" else r"C:\Program Files\Git\bin\bash.exe")


class FeaturePaths(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="assembly probe ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in ("scripts", "templates"):
            shutil.copytree(ROOT / ".specify" / name, self.root / ".specify" / name)
        (self.root / "spec/specs").mkdir(parents=True)
        (self.root / "spec/AGENTS.md").touch()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("SPECIFY_")}
        self.env.update(SPECIFY_FEATURE=FEATURE, SPECIFY_FEATURE_DIRECTORY=SELECTED)

    def invoke(self, *args, script="create-new-feature", denied=False):
        result = subprocess.run(
            [BASH, f".specify/scripts/bash/{script}.sh", "--json", *args],
            env=self.env, cwd=self.root, capture_output=True, text=True, timeout=30,
        )
        self.assertFalse((self.root / "specs").exists(), "unexpected top-level specs")
        if denied:
            self.assertNotEqual(result.returncode, 0)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_matches_planning(self):
        args = ["--number", "2", "--short-name", "review-probe", "Review probe"]
        dry = self.invoke("--dry-run", *args)
        self.assertTrue(dry["SPEC_FILE"].endswith("/" + SELECTED + "/spec.md"), dry)
        self.assertFalse((self.root / SELECTED).exists())
        self.assertFalse((self.root / ".specify/feature.json").exists())
        created = self.invoke("Review probe")
        self.assertEqual(dry["SPEC_FILE"], created["SPEC_FILE"])
        self.assertEqual(created["BRANCH_NAME"], FEATURE)
        self.assertTrue((self.root / SELECTED / "spec.md").stat().st_size)
        selection = json.loads((self.root / ".specify/feature.json").read_text())
        self.assertEqual(selection["feature_directory"], SELECTED)
        plan = self.invoke(script="setup-plan")
        self.assertEqual(created["SPEC_FILE"], plan["FEATURE_SPEC"])
        self.assertTrue((self.root / SELECTED / "plan.md").stat().st_size)
        self.invoke(*args, denied=True)

    def test_refuse_missing_or_conflicting_selection(self):
        for path in ("", "specs/" + FEATURE, "spec/specs/../" + FEATURE, "spec/specs/003-other"):
            with self.subTest(path=path):
                self.env["SPECIFY_FEATURE_DIRECTORY"] = path
                self.invoke("Review probe", denied=True)
        self.env["SPECIFY_FEATURE_DIRECTORY"] = SELECTED
        self.invoke("--number", "3", "Review probe", denied=True)
        self.invoke("--short-name", "different", "Review probe", denied=True)
        del self.env["SPECIFY_FEATURE"]
        self.invoke("Review probe", denied=True)
        self.assertFalse((self.root / SELECTED).exists())
        self.assertFalse((self.root / ".specify/feature.json").exists())


if __name__ == "__main__":
    unittest.main()
