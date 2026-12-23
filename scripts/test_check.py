"""python -m unittest discover -s scripts"""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import check


class CheckTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "package"
        shutil.copytree(check.ROOT, self.root, ignore=shutil.ignore_patterns(".git"))
        self.skill = self.root / "skills/licence-choice"

    def edit(self, path: str, change) -> None:
        data = check.read(self.root, path)
        change(data)
        (self.root / path).write_text(json.dumps(data), "utf-8")

    def assert_problem(self, words: str) -> None:
        problems = check.check(self.root)
        self.assertTrue(any(words in p for p in problems), problems)

    def test_the_package_passes(self) -> None:
        self.assertEqual(check.check(self.root), [])

    def test_manifests_that_disagree(self) -> None:
        self.edit("plugin.json", lambda d: d.update(version="9.9.9"))
        self.assert_problem("version differs")

    def test_an_unpinned_server(self) -> None:
        source = "git+https://github.com/data-director-agent/data-director"
        for args in (
            ["data-director-mcp-spdx", "stdio"],
            ["--from", f"{source}@main#subdirectory=mcp-spdx", "data-director-mcp-spdx", "stdio"],
        ):
            with self.subTest(args=args):
                self.edit("mcp.json", lambda d, args=args: d["mcpServers"]["spdx"].update(args=args))
                self.assert_problem("spdx must pin an exact version or a full commit")

    def test_a_published_server(self) -> None:
        args = ["data-director-mcp-spdx@0.1.0a1", "stdio"]
        self.edit("mcp.json", lambda d: d["mcpServers"]["spdx"].update(args=args))
        self.assertNotIn("spdx", " ".join(check.check_servers(self.root)))

    def test_servers_from_two_commits(self) -> None:
        def change(data) -> None:
            args = data["mcpServers"]["spdx"]["args"]
            args[1] = args[1].replace(check.source_commit(args), "0" * 40)

        self.edit("mcp.json", change)
        self.assert_problem("must share one commit")

    def test_a_server_opencode_does_not_have(self) -> None:
        self.edit("opencode/opencode.json", lambda d: d["mcp"]["servers"].pop("spdx"))
        self.assert_problem("out of date")

    def test_a_skill_with_a_script(self) -> None:
        (self.skill / "run.sh").write_text("echo", "utf-8")
        self.assert_problem("text in references/ only")

    def test_a_skill_whose_name_is_not_its_folder(self) -> None:
        self.skill.rename(self.root / "skills/other")
        self.assert_problem("name must match the folder")

    def test_a_broken_link(self) -> None:
        (self.skill / "references/trade-offs.md").unlink()
        self.assert_problem("broken link")


if __name__ == "__main__":
    unittest.main()
