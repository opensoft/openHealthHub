"""Guard approved qualification instructions across all three assembly views."""
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1]
SLUG = "014-exchange-operations"


class Instructions(unittest.TestCase):
    def test_identical_launch_and_boundaries(self):
        command = 'python3 -IB intake.py "$PEERS" < approval.json'
        self.assertIn(command, (BASE/"code/operations/operator.md").read_text())
        for repo in (BASE, BASE/"code", BASE/"spec"):
            with self.subTest(repo=repo.name):
                readme = (repo/"README.md").read_text()
                for text in ("0.14.0", SLUG, command, "OpenEMR 8.6.0", "ineligible",
                             "offline", "synthetic", "site acceptance", "operator.md"):
                    self.assertIn(text, readme)

    def test_local_paths_and_candidate_instructions(self):
        import re
        for repo in (BASE, BASE/"code", BASE/"spec"):
            readme = (repo/"README.md").read_text()
            for url in re.findall(r"\]\(([^)]+)\)", readme):
                if not url.startswith(("https://", "#")):
                    path = (repo/url.split("#")[0]).resolve()
                    self.assertTrue(path.is_relative_to(BASE) and path.is_file(), url)
        self.assertIn("python3 -IB code/operations/bundle.py", (BASE/"code/README.md").read_text())
        self.assertIn("python3 -IB code/operations/evidence14.py", (BASE/"code/README.md").read_text())


if __name__ == "__main__":
    unittest.main()
