"""Tests of the s7awl wrapper: defaults and result counting. No machine data, no .NET."""
import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from arc_analyser.step7 import s7_dotnet_awl as wrapper


class DefaultsTest(unittest.TestCase):
    def test_decoder_is_found_in_the_repository_from_any_directory(self) -> None:
        with mock.patch.dict(os.environ):
            os.environ.pop("S7AWL_DLL", None)
            path = wrapper.default_s7awl()
        self.assertTrue(path.is_absolute())
        self.assertEqual(path.name, "s7awl.dll")
        self.assertIn(wrapper.REPO / "tools" / "s7awl", path.parents)

    def test_environment_overrides_defaults(self) -> None:
        with mock.patch.dict(os.environ, {"S7AWL_DLL": "x.dll", "DOTNET_ROOT": "net"}):
            self.assertEqual(wrapper.default_s7awl(), Path("x.dll"))
            self.assertEqual(wrapper.default_dotnet_root(), Path("net"))


class RunTest(unittest.TestCase):
    def test_reported_count_comes_from_this_run(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "proj").mkdir()
            for f in ("proj/p.s7p", "s7awl.dll", "dotnet", "dotnet.exe"):
                (root / f).write_bytes(b"")
            out = root / "out"
            out.mkdir()
            (out / "old.awl").write_text("left over from an earlier run")
            done = subprocess.CompletedProcess([], 0, stdout="exported : 98 file(s)\n", stderr="")
            printed = io.StringIO()
            with mock.patch.object(wrapper, "DOTNET_ROOT", root), \
                    mock.patch.object(wrapper.subprocess, "run", return_value=done), \
                    contextlib.redirect_stdout(printed):
                code = wrapper.main([str(root / "proj"), "--out", str(out), "--all",
                                     "--s7awl", str(root / "s7awl.dll")])
        self.assertEqual(code, 0)
        self.assertIn("98 AWL file(s)", printed.getvalue())


if __name__ == "__main__":
    unittest.main()
