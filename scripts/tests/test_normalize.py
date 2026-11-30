from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from scripts.normalize_transcript import normalize
from scripts.soc_common import Transcript, read_transcript, write_transcript

SCRIPTS = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "fixtures"


def run_script(name, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / name), *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8")


class NormalizeTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def normalized(self, content):
        path = self.root / "input.bin"
        path.write_text(content, encoding="utf-8")
        return normalize(path, {})

    def test_formats(self):
        samples = (
            "WEBVTT\n\nNOTE comment\nnot a subtitle\n\n"
            "cue-1\n00:03.100 --> 00:05.200 align:start\n<c>Hello</c><00:04.000> &amp; bye",
            "1\n00:00:03,100 --> 00:00:05,200\nHello & bye",
            '{"body":[{"from":3.1,"to":5.2,"content":"Hello\\n& bye"}]}',
            '{"events":[{"tStartMs":0},{"tStartMs":2500,"segs":[{"utf8":" "}]},'
            '{"tStartMs":3100,"dDurationMs":2100,"segs":[{"utf8":"Hello & bye"}]}]}',
            "# title\n[0:03] Hello & bye\n0:05\nNext line",
            "# title\n0:03 Hello & bye\n0:05 Next line",
        )
        for sample in samples:
            with self.subTest(sample=sample):
                result = self.normalized(sample)
                self.assertEqual(result.lines[0], (3, "Hello & bye"))
                self.assertEqual(result.meta["duration"], "0:05")

    def test_youtube_auto_rolling(self):
        result = self.normalized(
            "WEBVTT\n\n00:01.000 --> 00:02.000\na\n\n"
            "00:02.000 --> 00:03.000\na\nb\n\n00:03.000 --> 00:04.000\nb\nc\n")
        self.assertEqual(result.lines, [(1, "a"), (2, "b"), (3, "c")])

    def test_coursera_vtt_omits_audio_only_cues(self):
        path = self.root / "coursera.en.vtt"
        path.write_text(
            "WEBVTT\n\n"
            "00:04:23.580 --> 00:04:28.710\nAn example [with context].\n\n"
            "00:04:28.710 --> 00:04:32.573\n[NASA]\n\n"
            "76\n00:04:32.573 --> 00:04:40.099\n[BLANK_AUDIO]\n[MUSIC]",
            encoding="utf-8",
        )
        result = normalize(path, {"platform": "coursera"})
        self.assertEqual(result.lines, [(263, "An example [with context]."), (268, "[NASA]")])
        self.assertEqual(result.meta["duration"], "4:40")

    def test_legacy_txt(self):
        result = normalize(FIXTURES / "01_week-1-introduction.txt", {})
        self.assertEqual(result.lines[0], (3, "Welcome to the specimen desk."))

    def test_unknown_format_exit2(self):
        path = self.root / "input.txt"
        path.write_text("unrecognized", encoding="utf-8")
        result = self.run_cli(path)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("无法识别的字幕格式", result.stderr)
        self.assertTrue(result.stderr.startswith("错误 [I1]"))

    def run_cli(self, path):
        return run_script("normalize_transcript.py", path, "-o", self.root / "01_intro.txt",
                          "--platform", "deeplearning-ai", "--course", "AI", "--video", "Intro",
                          "--url", "https://example.org")

    def test_build_index(self):
        result = self.run_cli(FIXTURES / "01_week-1-introduction.txt")
        self.assertEqual(result.returncode, 0, result.stderr)
        transcript = read_transcript(self.root / "01_intro.txt")
        self.assertEqual(transcript.meta["source"], "manual")
        index = self.root / "INDEX.md"
        result = run_script("build_index.py", self.root, "-o", index)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = index.read_text(encoding="utf-8")
        for fragment in ("## 01 Intro", "https://example.org", "- 0:03"):
            self.assertIn(fragment, output)

    def test_index_counts_all_subtitle_words(self):
        for name, title, duration, lines in (
            ("01_first", "First video", "0:59", [(0, "Hello, AI!"), (10, "It's state-of-the-art. 123"),
                                                  (40, "中文 plain words.")]),
            ("02_second", "Second video", "1:02:03", [(0, "纯中文，只有 123。")]),
        ):
            write_transcript(Transcript({"video": title, "duration": duration, "url": "https://example.org"},
                                        lines), self.root / f"{name}.txt")

        index = self.root / "INDEX.md"
        result = run_script("build_index.py", self.root, "-o", index)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = index.read_text(encoding="utf-8")
        self.assertIn("## 01 First video（0:59）\n时长 0:59，英文约 6 词\n", output)
        self.assertIn("## 02 Second video（1:02:03）\n时长 1:02:03，英文约 0 词\n", output)
        self.assertNotIn("state-of-the-art", output)
