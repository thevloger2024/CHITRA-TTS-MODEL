import io
import json
import tempfile
import unittest
import wave
from array import array
from pathlib import Path

from chitra_tts.contracts import VoiceAudio, VoiceStatus
from chitra_tts.evaluation import EvaluationCorpusError, run_hindi_evaluation


def make_test_wav() -> bytes:
    buffer = io.BytesIO()
    samples = array("h", [500, -500, 1000, -1000] * 3000)
    with wave.open(buffer, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(24_000)
        writer.writeframes(samples.tobytes())
    return buffer.getvalue()


class FakeVoice:
    def __init__(self, *, ready: bool = True, fail_on: str | None = None):
        self.ready = ready
        self.fail_on = fail_on
        self.requests = []

    def status(self):
        return VoiceStatus(
            ready=self.ready,
            voice_asset_id="ASSET-007",
            offline_only=True,
            rights_verified=True,
            message="fake test voice" if self.ready else "not ready",
        )

    def synthesize(self, request):
        self.requests.append(request)
        if request.text == self.fail_on:
            raise RuntimeError("synthetic test failure")
        return VoiceAudio(make_test_wav(), "audio/wav", 24_000, 1)


def write_corpus(path: Path, cases):
    path.write_text(
        json.dumps({"schema_version": 1, "language": "hi-IN", "cases": cases}, ensure_ascii=False),
        encoding="utf-8",
    )


class HindiEvaluationTests(unittest.TestCase):
    def test_generates_each_case_and_saves_private_diagnostics_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corpus = root / "corpus.json"
            output = root / "output"
            write_corpus(
                corpus,
                [
                    {"id": "HI-001", "category": "greeting", "text": "नमस्कार।"},
                    {"id": "HI-002", "category": "question", "text": "क्या आप तैयार हैं?"},
                ],
            )
            voice = FakeVoice()
            report = run_hindi_evaluation(voice, corpus_path=corpus, output_root=output)

            self.assertEqual(report["case_count"], 2)
            self.assertEqual(report["file_check_passed"], 2)
            self.assertEqual(report["failed"], 0)
            self.assertEqual([request.language for request in voice.requests], ["hi-IN", "hi-IN"])
            self.assertEqual([request.text for request in voice.requests], ["नमस्कार।", "क्या आप तैयार हैं?"])
            run_dir = Path(report["output_directory"])
            self.assertTrue((run_dir / "HI-001.wav").is_file())
            self.assertTrue((run_dir / "HI-002.wav").is_file())
            report_file = run_dir / report["report_file"]
            self.assertTrue(report_file.is_file())
            saved = json.loads(report_file.read_text(encoding="utf-8"))
            self.assertEqual(saved["file_check_passed"], 2)
            self.assertNotIn("reference_transcript", saved)

    def test_rejects_duplicate_case_ids_before_synthesis(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corpus = root / "corpus.json"
            write_corpus(
                corpus,
                [
                    {"id": "HI-001", "category": "a", "text": "पहला।"},
                    {"id": "HI-001", "category": "b", "text": "दूसरा।"},
                ],
            )
            voice = FakeVoice()
            with self.assertRaisesRegex(EvaluationCorpusError, "Duplicate corpus case id"):
                run_hindi_evaluation(voice, corpus_path=corpus, output_root=root / "out")
            self.assertEqual(voice.requests, [])

    def test_rejects_non_hindi_corpus(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corpus = root / "corpus.json"
            corpus.write_text(
                json.dumps({"schema_version": 1, "language": "en-IN", "cases": []}),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(EvaluationCorpusError, "only hi-IN"):
                run_hindi_evaluation(FakeVoice(), corpus_path=corpus, output_root=root / "out")

    def test_blocks_when_selected_voice_is_not_ready(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corpus = root / "corpus.json"
            write_corpus(corpus, [{"id": "HI-001", "category": "basic", "text": "नमस्कार।"}])
            with self.assertRaisesRegex(RuntimeError, "not ready"):
                run_hindi_evaluation(
                    FakeVoice(ready=False),
                    corpus_path=corpus,
                    output_root=root / "out",
                )
            self.assertFalse((root / "out").exists())

    def test_records_case_failure_and_continues_with_next_case(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corpus = root / "corpus.json"
            write_corpus(
                corpus,
                [
                    {"id": "HI-001", "category": "failure", "text": "पहला।"},
                    {"id": "HI-002", "category": "success", "text": "दूसरा।"},
                ],
            )
            report = run_hindi_evaluation(
                FakeVoice(fail_on="पहला।"),
                corpus_path=corpus,
                output_root=root / "out",
            )
            self.assertEqual(report["file_check_passed"], 1)
            self.assertEqual(report["failed"], 1)
            self.assertEqual(report["results"][0]["status"], "failed")
            self.assertEqual(report["results"][0]["error_type"], "RuntimeError")
            self.assertEqual(report["results"][1]["status"], "pass_file_checks")


if __name__ == "__main__":
    unittest.main()
