"""Tests of the mc7dis wrapper (route B). Synthetic project, no mc7dis needed."""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from step7_fixtures import write_project_zip

from arc_analyser.step7 import s7_awl

SRC = Path(__file__).resolve().parents[1] / "src"


class StartTest(unittest.TestCase):
    def test_module_starts_with_only_src_on_the_path(self) -> None:
        env = dict(os.environ, PYTHONPATH=str(SRC))
        done = subprocess.run([sys.executable, "-m", "arc_analyser.step7.s7_awl", "--help"],
                              capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)


class FindDecoderTest(unittest.TestCase):
    def test_decoder_in_the_current_folder_is_returned_as_absolute_path(self) -> None:
        before = Path.cwd()
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "mc7dis").write_bytes(b"")
            os.chdir(td)
            try:
                found = s7_awl.find_mc7dis()
            finally:
                os.chdir(before)
        self.assertIsNotNone(found)
        self.assertTrue(found.is_absolute())


class DecodeTest(unittest.TestCase):
    def test_block_is_decoded_and_annotated(self) -> None:
        done = subprocess.CompletedProcess(
            [], 0, stdout="0000: A I 36.6\n0002: S Q 33.0\n", stderr="")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            project = write_project_zip(root / "p.zip")
            (root / "mc7dis").write_bytes(b"")
            with mock.patch.object(s7_awl.subprocess, "run", return_value=done), \
                    contextlib.redirect_stdout(io.StringIO()):
                code = s7_awl.main([str(project), "--out", str(root / "out"), "--awl-all",
                                    "--mc7dis", str(root / "mc7dis")])
            text = (root / "out" / "awl" / "FC67.awl").read_text(encoding="utf-8")
        self.assertEqual(code, 0)
        self.assertRegex(text, r"A I 36\.6\s+; 60Q1")
        self.assertRegex(text, r"S Q 33\.0\s+; 60K1")


if __name__ == "__main__":
    unittest.main()
