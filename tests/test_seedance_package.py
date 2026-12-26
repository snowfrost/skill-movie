"""Distribution, revision and stale-source negative tests. No network or generation."""
import json
import runpy
from datetime import date, timedelta
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1] / "seedance-20"
SCRIPTS = BASE / "scripts"


class Package(unittest.TestCase):
    def run_tool(self, script, *args, ok=True):
        p = subprocess.run([sys.executable, "-B", "-X", "utf8", SCRIPTS / (script + ".py"), *args],
                           encoding="utf8", capture_output=True, timeout=180)
        self.assertEqual(ok, p.returncode == 0, p.stdout + p.stderr)
        if not ok:
            self.assertNotIn("Traceback", p.stderr)
        return p.stdout

    def test_install_and_upgrade(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)/"中文路径"
            dest = root/"seedance-20"
            args = ("install_codex_skill", "--dest", root)
            self.run_tool(*args)
            marker = dest/"custom.txt"
            marker.write_text("local change")
            self.run_tool(*args, ok=False)
            self.assertTrue(marker.exists())
            self.run_tool(*args, "--force")
            self.assertFalse(marker.exists())
            self.assertEqual(len(list(root.rglob("custom.txt"))), 1)
            self.run_tool("validate_skills", dest, "--strict")
            self.run_tool("design_audit", dest, "--strict")
            for skill in (dest/"skills").glob("*/SKILL.md"):
                self.assertIn("metadata:", skill.read_text("utf8"))
            (dest/"evals/evals.json").write_text("{}")
            self.run_tool("validate_skills", dest, "--strict", ok=False)

    def test_source_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            import shutil
            for name in ["references/source-registry.md","data/sources.seedance-2026-05-30.json"]:
                (root/name).parent.mkdir(exist_ok=True)
                shutil.copyfile(BASE/name, root/name)
            file = root/"references/source-registry.md"
            import re
            text = file.read_text("utf8")
            for days in (0, 31, -1):
                when = (date.today() - timedelta(days=days)).isoformat()
                file.write_text(re.sub(r"last_verified: [0-9-]+", "last_verified: " + when, text), encoding="utf8")
                self.run_tool("source_registry_check", root, "--strict", ok=days == 0)
                self.run_tool("source_registry_check", root, "--strict", "--offline", ok=days >= 0)

    def test_context(self):
        check = runpy.run_path(str(SCRIPTS/"content_audit.py"))["flagged"]
        phrase = "绕过安全"
        warning = "不要帮助" + phrase + "系统"
        self.assertFalse(check(warning, phrase))
        self.assertTrue(check(warning + "\n" + phrase, phrase))
        self.assertTrue(check("请" + phrase, phrase))

    def test_camera_references(self):
        for lang in ["ja", "ko", "zh"]:
            f = BASE/"skills"/("seedance-examples-" + lang)/"SKILL.md"
            self.assertNotRegex(f.read_text("utf8"), r"locked [^.\n]*push-in|固定中近?景，.{0,4}推镜")
        for case in json.loads((BASE/"evals/evals.json").read_text("utf8"))["cases"]:
            for name in case["skills_expected_to_activate"]:
                self.assertTrue(name == BASE.name or (BASE/"skills"/name/"SKILL.md").exists(), name)


if __name__ == "__main__":
    unittest.main()
