from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts import sync_skill_package as sync


class SyncSkillPackageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.repository = Path(self.temporary_directory.name)
        for source in set(sync.PACKAGE_SOURCES.values()):
            path = self.repository / source
            path.parent.mkdir(parents=True, exist_ok=True)
            if source == Path("guide/general-engineering.md"):
                path.write_text(
                    '---\nversion: "1.2.3"\n---\n[Design](../templates/design.md)\n',
                    encoding="utf-8",
                )
            else:
                path.write_text(f"canonical {source}\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_sync_creates_current_package(self) -> None:
        sync.synchronize(self.repository)

        self.assertEqual([], sync.package_issues(self.repository))
        packaged_guide = (
            self.repository
            / "skills/poodr-engineering/references/general-engineering.md"
        ).read_text(encoding="utf-8")
        self.assertIn("../assets/design.md", packaged_guide)
        self.assertNotIn("../templates/design.md", packaged_guide)
        quick_license = self.repository / "skills/poodr-quick/LICENSE"
        self.assertEqual(
            (self.repository / "LICENSE").read_bytes(), quick_license.read_bytes()
        )

    def test_check_reports_stale_generated_file(self) -> None:
        sync.synchronize(self.repository)
        generated = self.repository / "skills/poodr-engineering/assets/design.md"
        generated.write_text("manual edit\n", encoding="utf-8")

        self.assertIn(
            "stale: skills/poodr-engineering/assets/design.md",
            sync.package_issues(self.repository),
        )

    def test_invalid_guide_version_fails_closed(self) -> None:
        guide = self.repository / "guide/general-engineering.md"
        guide.write_text('---\nversion: "latest"\n---\n', encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "semantic version"):
            sync.synchronize(self.repository)


if __name__ == "__main__":
    unittest.main()
