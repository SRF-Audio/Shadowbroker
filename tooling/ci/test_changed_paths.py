import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import changed_paths as cp

RULES = json.loads((Path(__file__).parent / "paths.json").read_text(encoding="utf-8"))


def on(*files):
    return {name for name, value in cp.classify(files, RULES).items() if value}


class Classify(unittest.TestCase):
    def test_frontend_only(self):
        self.assertEqual(on("frontend/src/app/page.tsx"), {"frontend", "image_frontend", "code"})

    def test_backend_only(self):
        self.assertEqual(
            on("backend/services/x.py"),
            {"backend", "windows", "image_backend", "code"},
        )

    def test_readme_runs_docs_only(self):
        self.assertEqual(on("README.md", "docs/a.md"), {"docs"})

    def test_mesh_docs_also_run_backend(self):
        self.assertEqual(on("docs/mesh/threat-model.md"), {"docs", "backend"})

    def test_helm_chart(self):
        self.assertEqual(on("helm/chart/values.yaml"), {"helm", "code"})

    def test_tooling_runs_toolchain_and_code(self):
        self.assertEqual(on("tooling/hooks/x.py"), {"toolchain", "code"})

    def test_ci_workflow_runs_all_product_jobs(self):
        self.assertEqual(
            on(".github/workflows/ci.yml"),
            {"frontend", "backend", "windows", "code"},
        )

    def test_ignored_runs_nothing(self):
        self.assertEqual(on("viewer/README.md", "renovate.json"), set())

    def test_unmatched_file_runs_product_jobs(self):
        self.assertEqual(on("start.sh"), {"frontend", "backend", "windows", "code"})

    def test_mixed_change_unions(self):
        self.assertEqual(
            on("README.md", "frontend/src/a.ts"),
            {"docs", "frontend", "image_frontend", "code"},
        )

    def test_unknown_event_runs_everything(self):
        self.assertTrue(all(cp.all_groups(RULES).values()))

    def test_glob_matching(self):
        self.assertTrue(cp.matches("a/b/c.md", ["**/*.md"]))
        self.assertTrue(cp.matches("c.md", ["**/*.md"]))
        self.assertFalse(cp.matches("a/c.mdx", ["**/*.md"]))
        self.assertTrue(cp.matches("docker-compose.e2e.yml", ["docker-compose*.yml"]))


if __name__ == "__main__":
    unittest.main()
