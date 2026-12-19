"""Check the Claude upload independently of the OpenAI release."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from scripts import build_claude, release


class ClaudePackageTests(unittest.TestCase):
    def test_only_model_guidance_changes(self):
        source = release._snapshot_runtime()
        with tempfile.TemporaryDirectory() as directory, patch.object(release, "ROOT", Path(directory)):
            for name, data in source.items():
                path = Path(directory) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            with ZipFile(build_claude.build()) as archive:
                self.assertCountEqual(archive.namelist(), [
                    "proofreader-pro/SKILL.md",
                    "proofreader-pro/agents/openai.yaml",
                    "proofreader-pro/scripts/text_metrics.py",
                ])
                for name in archive.namelist():
                    data = archive.read(name)
                    if name.endswith("SKILL.md"):
                        self.assertIn(b"In Claude and other hosts, start with the default model and effort", data)
                        data = data.replace(build_claude.CLAUDE.encode(), build_claude.ORIGINAL.encode())
                    self.assertEqual(data, source["skills/" + name])
