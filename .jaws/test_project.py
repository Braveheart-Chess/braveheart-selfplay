"""Check the committed request and job destination without launching a task."""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PositionsTest(unittest.TestCase):
    def test_production_request(self):
        request = ROOT / ".jaws/project.hcl"
        self.assertFalse(request.parent.is_symlink())
        self.assertFalse(request.is_symlink())
        for other in ("project.hcl", "jaws.hcl", ".jaws/jaws.hcl"):
            self.assertFalse((ROOT / other).exists() or (ROOT / other).is_symlink(), other)

        # Snapshot the small reviewed request, allowing indentation changes.
        expected = """
            contract_version = "0.18.0"
            project = "braveheart-selfplay"
            resource "positions" {
                uses = "private-bucket"
                environment = "prod"
            }
        """
        self.assertEqual(request.read_text().split(), expected.split())

    def test_jobs_use_the_production_bucket_and_legacy_prefix(self):
        bucket = (ROOT / "ci/positions-bucket").read_text().strip()
        self.assertEqual(bucket, "braveheart-selfplay-positions")
        self.assertIn("prefix: data/", (ROOT / "jaws.yaml").read_text())
        for job in ("datagen", "relabel"):
            workflow = (ROOT / f".github/workflows/{job}.yml").read_text()
            self.assertIn("bucket=$(<ci/positions-bucket)", workflow)
            self.assertRegex(workflow, r"prefix=\$\(yq .*\.prefix .* jaws\.yaml\)")


if __name__ == "__main__":
    unittest.main()
