"""Offline regressions. Run python -m unittest discover -s tests -v in the bundle."""
from pathlib import Path
import importlib.util
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
from unittest import mock
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MEDIA = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
VISION = all(importlib.util.find_spec(m) for m in ("cv2", "numpy", "PIL"))


class Movie(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name).resolve()
        self.env = dict(os.environ, USERPROFILE=tmp.name, HOME=tmp.name,
                        CODEX_HOME=tmp.name, SKILLS_ROOT=str(ROOT),
                        AUTOMATIONS_ROOT=str(self.work / "automation"),
                        EVOLUTION_STATE_ROOT=str(self.work / "state"),
                        CAPSULE_DB=str(self.work / "state/db.sqlite"),
                        PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
                        TMP=tmp.name, TEMP=tmp.name)

    def cli(self, *args, success=True):
        result = subprocess.run(list(map(str, args)), cwd=self.work, env=self.env,
                                capture_output=True, encoding="utf8", errors="replace", timeout=420)
        self.assertEqual(result.returncode == 0, success, result.stderr[-1200:] + result.stdout[-300:])
        return result.stdout

    def script(self, name, *args, **kwargs):
        return self.cli(sys.executable, "-B", ROOT / name, *args, **kwargs)

    def make_video(self, name, *options):
        pic = self.work / (name + ".mp4")
        self.cli("ffmpeg", "-v", "error", "-n", "-f", "lavfi", "-i",
                 "testsrc2=s=320x180:r=20:d=2", *options, "-c:v", "libx264", pic)
        return pic

    @unittest.skipUnless(MEDIA and VISION, "Requires FFmpeg, ffprobe, OpenCV, NumPy and Pillow")
    def test_review(self):
        from PIL import Image
        for flag, mode, options in [
            ("--out-dir", "vfr", ("-vf", "setpts='if(lt(N,20),N,2*N-20)'", "-fps_mode", "vfr")),
            ("--output", "cfr", ()),
        ]:
            pic = self.make_video(mode, *options)
            output = self.work / ("测试" + mode)
            self.script("ai-video-output-review/scripts/inspect_video.py",
                        pic, "--samples", 3, flag, output)
            data = json.loads((output / "review.json").read_text("utf8"))
            self.assertEqual(data["metadata"]["timestamp_source"], "ffprobe_pts")
            self.assertEqual([x["time_seconds"] for x in data["uniform_samples"]],
                             [0, 1, 2.9 if mode == "vfr" else 1.95])
            for item in data["uniform_samples"] + data["scene_samples"]:
                with Image.open(item["path"]) as image:
                    image.load()
                    self.assertEqual(image.size, (320, 180))

    def test_route_contract(self):
        director = ROOT / "director-workflow-70"
        preflight = ROOT / "ai-video-prompt-preflight"
        stack = director / "references/mandatory-stack.md"
        docs = [(director / "SKILL.md").read_text("utf8"),
                (preflight / "SKILL.md").read_text("utf8"), stack.read_text("utf8")]
        for doc in docs:
            for key in ("task", "stage", "host/model/mode", "layers", "triggers",
                        "owners", "files_read", "skips", "status"):
                self.assertIn(chr(96) + key + chr(96), doc)
            self.assertIn("incomplete", doc)
            self.assertIn("MiniMax H3", doc)
        self.assertIn("Storyboard only", docs[0])
        self.assertIn("For an existing prompt with no prior context", docs[1])
        self.assertIn("limited review", docs[1])
        self.assertIn("../director-workflow-70/references/mandatory-stack.md", docs[1])
        self.assertNotIn("film-skill-orchestrator", docs[1])
        for base, doc in zip((director, preflight), docs):
            for ref in re.findall(r"\x60(\.\./[^ ]+?\.md)\x60", doc):
                self.assertTrue((base / ref).is_file(), ref)
        self.assertRegex(docs[0], r"entity-continuity-system. +-> .\$character-continuity-bible")
        self.assertIn("Skip local six-part", docs[1])

    @unittest.skipUnless(os.name == "nt" and shutil.which("powershell"), "Needs Windows PowerShell")
    def test_install_windows(self):
        self.check_install(["powershell", "-NoProfile", "-File"], "install.ps1")

    @unittest.skipUnless(os.name != "nt" and shutil.which("bash") or os.getenv("MOVIE_TEST_BASH"),
                         "Needs Bash (on Windows set MOVIE_TEST_BASH to Git Bash)")
    def test_install_bash(self):
        self.check_install([os.getenv("MOVIE_TEST_BASH") or "bash"], "install.sh")

    def check_install(self, shell, installer):
        # Even forced updates operate only on a synthetic directory in the temp profile.
        src = self.work / "src"
        src.mkdir()
        script = src / installer
        shutil.copyfile(ROOT / installer, script)
        probe = src / "sample" / "SKILL.md"
        probe.parent.mkdir()
        probe.write_text("current", "utf8")
        target = self.work / ".workbuddy/skills/sample/SKILL.md"
        self.env.pop("FORCE", None)
        self.cli(*shell, script)
        self.assertEqual(target.read_text("utf8"), "current")
        target.write_text("custom", "utf8")
        self.assertIn("skipped: 1", self.cli(*shell, script))
        self.assertEqual(target.read_text("utf8"), "custom")
        if installer.endswith(".sh"):
            self.env["FORCE"] = "1"
            result = self.cli(*shell, script)
        else:
            result = self.cli(*shell, script, "-Force")
        self.assertIn("updated: 1", result)
        self.assertEqual(target.read_text("utf8"), "current")
        backups = list((self.work / ".workbuddy/skill-backups").glob("*/sample/SKILL.md"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text("utf8"), "custom")

    def test_evolution(self):
        base = "global-skill-evolution/scripts/"
        audit = base + "skill_evolution_audit.py"
        engine = base + "capsule_engine.py"
        root = self.work / "skills"
        local = root / "group" / "inner"
        local.mkdir(parents=True)
        (local / "SKILL.md").write_text(
            "---\nname: inner\ndescription: test\n---\n[bad](../gone/references/test.md#anchor)", "utf8")
        self.env["SKILLS_ROOT"] = str(root)
        fresh = json.loads(self.script(audit, "audit"))
        self.assertFalse(Path(self.env["CAPSULE_DB"]).exists())
        self.assertEqual(fresh["skills"]["count"], 1)
        self.assertTrue(any("../gone/" in x["evidence"] for x in fresh["findings"]))
        self.env["SKILLS_ROOT"] = str(ROOT)
        first = json.loads(self.script(audit, "audit", "--record"))
        self.assertEqual(first["recorded_run_id"], 1)
        self.assertFalse([f for f in first["findings"] if f["severity"] == "high"])
        self.assertEqual(first["skills"]["count"], len(list(ROOT.glob("**/SKILL.md"))))
        shallow = json.loads(self.script(audit, "audit", "--top-level"))
        self.assertEqual(shallow["skills"]["count"], len(list(ROOT.glob("*/SKILL.md"))))
        for name, evidence in [("low", "0.80"), ("high", "0.95")]:
            def event(outcome, key):
                return json.loads(self.script(engine, "record", "--id", name,
                    "--outcome", outcome, "--context-key", key, "--result", "synthetic"))

            activate = (engine, "activate", "--id", name, "--target-skill", "demo")
            self.script(engine, "create", "--id", name, "--name", "sample",
                        "--capsule-class", "pattern", "--knowledge-kind", "rule",
                        "--summary", "demo", "--what-worked", "example",
                        "--when-to-apply", "scenes", "--why-it-works", "example",
                        "--failure-conditions", "synthetic", "--evidence-confidence", evidence)
            self.assertEqual(event("success", "A")["status"], "provisional")
            self.assertEqual(event("success", "B")["status"], "validated")
            self.script(engine, "activate", "--id", name, success=False)
            self.script(*activate)
            bad = event("counterexample", "B")
            self.assertEqual(bad["status"], "provisional")
            self.assertAlmostEqual(bad["evidence_confidence"], float(evidence) - 0.15)
            self.script(*activate, success=False)
            self.assertEqual(event("success", " ")["status"], "provisional")
            renewed = event("success", "C")
            self.assertEqual(renewed["status"], "validated" if name == "high" else "provisional")
            self.script(*activate, success=name == "high")
            self.assertTrue(json.loads(self.script(engine, "validate"))["ok"])

    def test_longform(self):
        folder = ROOT / "longform-skill-distiller"
        template = (folder / "templates/SKILL.md.template").read_text("utf8")
        trial = re.sub(r"\{\{.*?\}\}", "trial", template, flags=re.S)
        (self.work / "SKILL.md").write_text(trial, "utf8")
        fm = trial.split("---", 2)[1]
        self.assertEqual(re.findall(r"^([\w-]+):", fm, flags=re.M), ["name", "description", "metadata"])
        for field in ("source_book", "source_chapter", "tags", "related_skills"):
            self.assertIn("  " + field + ":", fm)
        for f in (folder / "templates").glob("*.json.template"):
            json.loads(f.read_text("utf8"))
        validator = Path(os.getenv("MOVIE_VALIDATOR", str(
            Path.home() / ".codex/skills/.system/skill-creator/scripts/quick_validate.py")))
        if validator.is_file():
            self.assertIn("valid", self.script(validator, self.work).lower())
        text = (folder / "SKILL.md").read_text("utf8")
        self.assertIn("相邻技能", text)
        self.assertLess(text.index("重复 owner 不得直接安装"), text.index("仅按已有授权部署"))
        self.assertLess(text.index("仅按已有授权部署"), text.index("安装后逐项核对"))

    @unittest.skipUnless(MEDIA, "Needs FFmpeg and ffprobe")
    def test_mix(self):
        f = "score-and-mix-picture/scripts/"
        search = f + "search_sfx.py"
        for flag in ("--json", "--plan-snippet"):
            self.assertEqual(json.loads(self.script(search, "鸟鸣", flag)), [])
        step = json.loads(self.script(search, "草地 脚步", "--limit", "1", "--plan-snippet"))
        self.assertEqual(len(step), 1)
        pic = self.make_video("picture", "-f", "lavfi", "-i", "anullsrc=r=48000:d=3", "-c:a", "aac")
        self.cli("ffmpeg", "-v", "error", "-n", "-f", "lavfi", "-i",
                 "anoisesrc=d=3:a=0.1:s=100", "-ar", 48000, "noise.wav")
        self.script(f + "probe_media.py", pic, "--output", "probe.json")
        summary = json.loads((self.work / "probe.json").read_text("utf8"))
        self.assertEqual(summary["duration"], 2.0)
        for enabled in (False, True):
            plan = {"picture": pic.name, "music": [{"path": "noise.wav"}],
                    "original_audio": {"enabled": enabled}, "sfx": step if enabled else [],
                    "master": {"music_target_lufs": -18, "full_mix_target_lufs": -14}}
            (self.work / "plan.json").write_text(json.dumps(plan), "utf8")
            output = self.work / ("fx" if enabled else "dry")
            self.script(f + "render_picture_mix.py", "plan.json", "--output-dir", output)
            report = json.loads((output / "mix-report.json").read_text("utf8"))
            self.assertAlmostEqual(report["picture"]["verified_span"]["duration"], 2.0)
            for name, bus in report["outputs"].items():
                self.assertAlmostEqual(bus["duration"], 2.0, delta=0.020)
                if name in ("music_edit", "full_mix"):
                    actual = float(bus["loudness"]["output_measurement"]["input_i"])
                    self.assertAlmostEqual(actual, -14 if name == "full_mix" else -18, delta=0.5)

    @unittest.skipUnless(MEDIA, "Needs FFmpeg and ffprobe")
    def test_sfx_catalog(self):
        target = self.work / "catalog.json"
        self.script("score-and-mix-picture/scripts/build_sfx_catalog.py",
                    "--output", target, "--workers", "4")
        def entries(path):
            data = json.loads(path.read_text("utf-8-sig"))["entries"]
            return {e["path"]: e["sha256"] for e in data}
        actual = entries(target)
        self.assertEqual(len(actual), 360)
        self.assertEqual(actual, entries(ROOT / "score-and-mix-picture/references/sfx-catalog.json"))

    def test_catalogs(self):
        bank = ROOT / "film-breakdown-distiller/references"
        titles = re.findall(r"^### (.+)$", (bank / "mechanism-bank.md").read_text("utf8"), re.M)
        index = re.findall(r"^- \x60([^\x60]+)\x60 - ", (bank / "mechanism-index.md").read_text("utf8"), re.M)
        self.assertEqual(len(set(titles)), 27)
        self.assertCountEqual(titles, index)
        for filename, key, identifier, count in [
            ("cinema-language-atlas/references/cinematic-vocabulary-index.json", "entries", "source_id", 350),
            ("mokeaigc-v9/references/v11-database/methods.json", "records", "id", 18),
            ("vfx-effect-construction-engine/references/vfx-atoms.json", "atoms", "id", 566)
        ]:
            records = json.loads((ROOT / filename).read_text("utf-8-sig"))[key]
            self.assertEqual(len(records), count)
            self.assertEqual(len({e[identifier] for e in records}), count)
            if key == "entries":
                self.assertEqual(sum(e["family"] == "film_stock" for e in records), 200)
                self.assertTrue(all(e["title"] and e["source_url"] for e in records))

    def test_portable_cases(self):
        known = {p.parent.name for p in ROOT.glob("*/SKILL.md")}
        total = 0
        unavailable = ("midjourney-generation-adapter", "creative-north-star",
                       "modular-text-bible", "cinematic-ai-image-prompt-library", "curate-image-grid")
        for file in ROOT.glob("*/test-prompts.json"):
            suite = json.loads(file.read_text("utf-8-sig"))
            cases = suite if isinstance(suite, list) else suite["test_cases"]
            total += len(cases)
            self.assertEqual(len({case["id"] for case in cases}), len(cases))
            for case in cases:
                with self.subTest(skill=file.parent.name, id=case["id"]):
                    self.assertTrue(case["prompt"].strip())
                    expectation = case.get("expected_owner") or case.get("expected_behavior") or case["expected"]
                    self.assertTrue(expectation)
                    if "expected_owner" in case:
                        self.assertIn(expectation, known)
                    for missing in unavailable:
                        self.assertNotIn(missing, str(expectation))
        self.assertGreaterEqual(total, 70)

    def test_vfx(self):
        script = "vfx-effect-construction-engine/scripts/search_vfx_atoms.py"
        for lang in ("魔法阵", "magic circle"):
            results = json.loads(self.script(script, lang, "--limit", 1, "--json"))
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["id"], "vfx_term_101")
            self.assertIn("vfx_term_101", self.script(script, lang, "--category", results[0]["category"]))
        self.assertEqual(json.loads(self.script(script, "zzznotfound999", "--json")), [])
        self.assertIn("No matching", self.script(script, "zzznotfound999"))
        self.script(script, "--limit", 0, success=False)

    @unittest.skipUnless(importlib.util.find_spec("bs4") and importlib.util.find_spec("requests"),
                         "Requires beautifulsoup4 and requests")
    def test_capture(self):
        module = runpy.run_path(str(ROOT / "reference-hunting-board/scripts/capture_web_reference.py"))
        save = module["save_capture"]
        parse = module["x_status_parts"]
        x = "https://x.com/sample/status/123?ref=example"
        self.assertEqual(parse(x), ("sample", "123"))
        web = "https://example.invalid/path/x.com/a/status/123"
        for url in (web, "https://notx.com/a/status/1", "https://x.com/a/status/1fake"):
            self.assertIsNone(parse(url))
        with mock.patch.dict(save.__globals__, request_json=mock.Mock(),
                             request_text=mock.Mock(return_value=(
                                 '<title>例子</title><p>段落</p><a href="/next">页</a>', "text/html"))):
            api = save.__globals__["request_json"]
            article = save(web, self.work).read_text("utf8")
            self.assertIn("https://example.invalid/next", article)
            api.assert_not_called()
            api.return_value = {"tweet": None, "code": 404, "text": "error"}
            failed = self.work / "failed"
            with self.assertRaises(RuntimeError):
                save(x, failed)
            self.assertFalse(list(failed.glob("*.md")))
            self.assertEqual(len(list(failed.glob("*.failed.json"))), 1)
            api.side_effect = [{"tweet": {}}, {"text": "fallback evidence"}]
            self.assertIn("fallback evidence", save(x, self.work).read_text("utf8"))
            api.side_effect = [{"code": 200, "tweet": {"text": "first source"}}]
            self.assertIn("first source", save(x, self.work).read_text("utf8"))
            api.side_effect = [{"tweet": {}}, {"mediaURLs": ["https://example.invalid/demo.jpg"]}]
            self.assertIn("demo.jpg", save(x, self.work).read_text("utf8"))
