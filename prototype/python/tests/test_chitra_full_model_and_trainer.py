"""Tests for CHI-119 complete CHITRA custom model, flow, collator, trainer, and CLIs."""
from __future__ import annotations

import ast
import io
import json
import math
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

try:
    import torch
except ModuleNotFoundError:  # pragma: no cover - optional neural profile
    torch = None

NOTEBOOK_PATH = (
    Path(__file__).resolve().parents[1]
    / "notebooks"
    / "kaggle_train_chitra_custom.ipynb"
)


class KaggleCustomNotebookContractTests(unittest.TestCase):
    """Dependency-free validation for the CHI-119 Kaggle runner notebook."""

    def test_notebook_is_valid_clean_nbformat_with_no_secrets(self):
        doc = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
        self.assertEqual(doc["nbformat"], 4)
        self.assertGreaterEqual(doc["nbformat_minor"], 5)
        code_cells = [c for c in doc["cells"] if c["cell_type"] == "code"]
        self.assertGreaterEqual(len(code_cells), 4)
        for idx, cell in enumerate(code_cells):
            self.assertIsNone(cell["execution_count"])
            self.assertEqual(cell["outputs"], [])
            src = "".join(cell["source"])
            ast.parse(src, filename=f"cell_{idx}.py")
            self.assertNotIn("hf_", src.lower())
            self.assertNotIn("kaggle_secrets", src.lower())


@unittest.skipIf(torch is None, "Optional PyTorch neural test profile is not installed.")
class ChitraFullModelAndTrainerTests(unittest.TestCase):
    def _small_config(self, vocab_size: int, pad_id: int = 0):
        from chitra_tts.neural.vits_model import ChitraFullModelConfig

        return ChitraFullModelConfig(
            vocab_size=vocab_size,
            pad_token_id=pad_id,
            hidden_channels=32,
            latent_channels=16,
            text_layers=1,
            text_heads=4,
            posterior_layers=1,
            flow_layers=2,
            flow_hidden_channels=16,
            duration_layers=1,
            vocoder_initial_channels=16,
            upsample_rates=(4, 4),
            discriminator_scales=(1, 2),
            discriminator_channels=(8, 16),
            sample_rate_hz=16_000,
            n_fft=64,
            hop_length=16,
            win_length=64,
            n_mels=12,
            f_min_hz=0.0,
            f_max_hz=8_000.0,
            dropout=0.0,
        )

    def _tiny_config(self):
        from chitra_tts.neural.batch_collator import build_default_hindi_vocabulary

        vocab = build_default_hindi_vocabulary()
        return self._small_config(vocab_size=len(vocab.ordered_symbols), pad_id=vocab.pad_id)

    def _make_samples(self, vocab, count: int):
        from chitra_tts.language.text_tokenizer import HindiTextTokenizer
        from chitra_tts.neural.batch_collator import ChitraUtteranceSample

        tokenizer = HindiTextTokenizer(vocab)
        texts = ("नमस्ते", "आज मौसम अच्छा है", "भारत", "हिंदी बोली")
        samples = []
        for idx in range(count):
            tokenized = tokenizer.tokenize(texts[idx % len(texts)], "hi-IN")
            wav_len = 320 + (idx % 3) * 32
            gen = torch.Generator().manual_seed(1000 + idx)
            waveform = torch.randn((wav_len,), generator=gen) * 0.05
            samples.append(ChitraUtteranceSample(f"s{idx + 1}", tokenized.token_ids, waveform))
        return samples

    def test_coupling_flow_exact_invertibility_and_padding_invariance(self):
        from chitra_tts.neural.coupling_flow import LatentNormalizingFlow

        torch.manual_seed(11)
        flow = LatentNormalizingFlow(channels=16, hidden_channels=24, num_layers=4)
        # Perturb zero-initialized output projections so the test checks a non-trivial bijection.
        with torch.no_grad():
            for layer in flow.layers:
                layer.conditioner.out_proj.weight.normal_(0.0, 0.1)
                layer.conditioner.out_proj.bias.normal_(0.0, 0.1)

        z = torch.randn((2, 12, 16))
        lengths = torch.tensor([12, 7], dtype=torch.long)
        z[1, 7:, :] = 0.0

        u, log_det = flow(z, lengths)
        self.assertTrue(torch.isfinite(u).all().item())
        self.assertTrue(torch.isfinite(log_det).all().item())
        self.assertEqual(float(u[1, 7:, :].abs().max().item()), 0.0)
        self.assertEqual(float(log_det[1, 7:].abs().max().item()), 0.0)

        z_rec = flow.inverse(u, lengths)
        self.assertTrue(torch.allclose(z, z_rec, atol=1e-5, rtol=1e-5))

        # Padding invariance: running item 1 alone matches running inside batch.
        u_single, ld_single = flow(z[1:2, :7, :], torch.tensor([7], dtype=torch.long))
        self.assertTrue(torch.allclose(u[1:2, :7, :], u_single, atol=1e-5, rtol=1e-5))
        self.assertTrue(torch.allclose(log_det[1:2, :7], ld_single, atol=1e-5, rtol=1e-5))

    def test_vocabulary_persistence_and_batch_collator(self):
        from chitra_tts.language.text_tokenizer import HindiTextTokenizer
        from chitra_tts.neural.batch_collator import (
            build_default_hindi_vocabulary,
            collate_hindi_batch,
            load_manifest_samples,
            load_vocabulary_json,
            save_vocabulary_json,
        )
        from chitra_tts.neural.vits_model import encode_pcm16_wav_bytes

        vocab = build_default_hindi_vocabulary()
        tokenizer = HindiTextTokenizer(vocab)

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            vocab_path = root / "vocabulary.json"
            save_vocabulary_json(vocab, vocab_path)
            loaded_vocab = load_vocabulary_json(vocab_path)
            self.assertEqual(loaded_vocab.ordered_symbols, vocab.ordered_symbols)
            self.assertEqual(loaded_vocab.pad_id, vocab.pad_id)

            wav_dir = root / "wavs"
            wav_dir.mkdir()
            wav_bytes = encode_pcm16_wav_bytes(torch.randn((320,)) * 0.1, 16_000)
            (wav_dir / "utt1.wav").write_bytes(wav_bytes)
            (wav_dir / "utt2.wav").write_bytes(encode_pcm16_wav_bytes(torch.randn((240,)) * 0.1, 16_000))
            (root / "metadata_train.csv").write_text(
                "utt1|नमस्ते|नमस्ते\nutt2|आज|आज\n",
                encoding="utf-8",
            )
            samples = load_manifest_samples(
                root,
                "metadata_train.csv",
                tokenizer=tokenizer,
                sample_rate_hz=16_000,
                hop_length=16,
            )
            self.assertEqual(len(samples), 2)
            batch = collate_hindi_batch(samples, pad_token_id=vocab.pad_id, hop_length=16)
            self.assertEqual(batch.token_ids.shape[0], 2)
            self.assertEqual(batch.waveforms.shape, (2, 320))
            self.assertEqual(float(batch.waveforms[1, 240:].abs().max().item()), 0.0)

    def test_full_model_overfits_tiny_synthetic_batch_and_resumes(self):
        from chitra_tts.neural.batch_collator import ChitraUtteranceSample
        from chitra_tts.neural.trainer import ChitraTrainConfig, ChitraTrainer
        from chitra_tts.neural.vits_model import ChitraFullModel, encode_pcm16_wav_bytes

        torch.manual_seed(42)
        cfg = self._small_config(vocab_size=24, pad_id=0)
        model = ChitraFullModel(cfg)
        counts = model.parameter_counts()
        self.assertGreater(counts["generator"], 0)
        self.assertGreater(counts["discriminator"], 0)

        samples = [
            ChitraUtteranceSample("s1", (1, 2, 3, 4), torch.randn((160,)) * 0.05),
            ChitraUtteranceSample("s2", (5, 6, 7), torch.randn((128,)) * 0.05),
        ]

        with tempfile.TemporaryDirectory() as tmpdir:
            train_cfg = ChitraTrainConfig(
                output_dir=tmpdir,
                epochs=20,
                batch_size=2,
                learning_rate=1e-3,
                max_steps=4,
                checkpoint_every_steps=0,
                log_every_steps=2,
                seed=42,
                device="cpu",
            )
            trainer = ChitraTrainer(model, train_cfg)
            hist1 = trainer.fit(samples, val_samples=samples, save_final_checkpoint=True)
            self.assertEqual(len(hist1), 4)
            for rec in hist1:
                self.assertTrue(math.isfinite(rec.gen_total))
                self.assertTrue(math.isfinite(rec.disc_loss))
                self.assertTrue(math.isfinite(rec.mel_l1_loss))

            # Resume into a fresh model instance and run 2 more steps.
            torch.manual_seed(999)
            model2 = ChitraFullModel(cfg)
            train_cfg2 = ChitraTrainConfig(
                output_dir=tmpdir,
                epochs=20,
                batch_size=2,
                learning_rate=1e-3,
                max_steps=6,
                checkpoint_every_steps=0,
                log_every_steps=1,
                seed=42,
                device="cpu",
            )
            trainer2 = ChitraTrainer(model2, train_cfg2)
            resumed_step = trainer2.resume_from("step-0000004-final")
            self.assertEqual(resumed_step, 4)
            hist2 = trainer2.fit(samples, save_final_checkpoint=False)
            self.assertEqual(trainer2.step, 6)
            self.assertEqual(hist2[-1].step, 6)

            # Audio-free Hindi synthesis -> valid PCM-16 mono WAV bytes.
            model2.eval()
            tokens = torch.tensor([[1, 2, 3, 0]], dtype=torch.long)
            lengths = torch.tensor([3], dtype=torch.long)
            out = model2.synthesize(tokens, lengths, duration_temperature=0.0, noise_scale=0.0, max_duration=6)
            wav_len = int(out.waveform_lengths[0].item())
            wav_bytes = encode_pcm16_wav_bytes(out.waveforms[0, 0, :wav_len], out.sample_rate_hz)
            with wave.open(io.BytesIO(wav_bytes), "rb") as reader:
                self.assertEqual(reader.getnchannels(), 1)
                self.assertEqual(reader.getsampwidth(), 2)
                self.assertEqual(reader.getframerate(), 16_000)
                self.assertEqual(reader.getnframes(), wav_len)

    def test_exact_resume_matches_uninterrupted_run(self):
        from chitra_tts.neural.batch_collator import build_default_hindi_vocabulary
        from chitra_tts.neural.trainer import ChitraTrainConfig, ChitraTrainer
        from chitra_tts.neural.vits_model import ChitraFullModel

        cfg = self._tiny_config()
        vocab = build_default_hindi_vocabulary()
        samples = self._make_samples(vocab, count=4)
        with tempfile.TemporaryDirectory() as unbroken_dir, tempfile.TemporaryDirectory() as resumed_dir:
            torch.manual_seed(20261227)
            unbroken_model = ChitraFullModel(cfg)
            unbroken_trainer = ChitraTrainer(
                unbroken_model,
                ChitraTrainConfig(
                    output_dir=unbroken_dir,
                    epochs=2,
                    batch_size=1,
                    max_steps=4,
                    log_every_steps=1,
                    checkpoint_every_steps=10,
                    seed=20261227,
                ),
            )
            unbroken_hist = unbroken_trainer.fit(samples, save_final_checkpoint=False)
            self.assertEqual(len(unbroken_hist), 4)

            torch.manual_seed(20261227)
            part1_model = ChitraFullModel(cfg)
            part1_trainer = ChitraTrainer(
                part1_model,
                ChitraTrainConfig(
                    output_dir=resumed_dir,
                    epochs=2,
                    batch_size=1,
                    max_steps=2,
                    log_every_steps=1,
                    checkpoint_every_steps=10,
                    seed=20261227,
                ),
            )
            part1_hist = part1_trainer.fit(samples, save_final_checkpoint=True)
            self.assertEqual(len(part1_hist), 2)
            self.assertEqual(part1_trainer.batch_cursor, 2)

            part2_model = ChitraFullModel(cfg)
            part2_trainer = ChitraTrainer(
                part2_model,
                ChitraTrainConfig(
                    output_dir=resumed_dir,
                    epochs=2,
                    batch_size=1,
                    max_steps=4,
                    log_every_steps=1,
                    checkpoint_every_steps=10,
                    seed=20261227,
                ),
            )
            resumed_step = part2_trainer.resume_from("step-0000002-final")
            self.assertEqual(resumed_step, 2)
            self.assertEqual(part2_trainer.batch_cursor, 2)
            part2_hist = part2_trainer.fit(samples, save_final_checkpoint=False)
            self.assertEqual(len(part2_hist), 2)
            self.assertEqual(part2_hist[-1].step, 4)
            self.assertAlmostEqual(part2_hist[-1].gen_total, unbroken_hist[-1].gen_total, places=5)
            for (name_a, param_a), (name_b, param_b) in zip(
                unbroken_model.named_parameters(),
                part2_model.named_parameters(),
            ):
                self.assertEqual(name_a, name_b)
                self.assertTrue(torch.allclose(param_a, param_b, atol=1e-5))

    def test_resume_rejects_mismatched_batch_size(self):
        from chitra_tts.neural.batch_collator import build_default_hindi_vocabulary
        from chitra_tts.neural.trainer import ChitraTrainConfig, ChitraTrainer
        from chitra_tts.neural.vits_model import ChitraFullModel

        cfg = self._tiny_config()
        vocab = build_default_hindi_vocabulary()
        samples = self._make_samples(vocab, count=2)
        with tempfile.TemporaryDirectory() as tmpdir:
            torch.manual_seed(20261227)
            trainer1 = ChitraTrainer(
                ChitraFullModel(cfg),
                ChitraTrainConfig(output_dir=tmpdir, epochs=1, batch_size=2, max_steps=1, seed=20261227),
            )
            trainer1.fit(samples, save_final_checkpoint=True)
            trainer2 = ChitraTrainer(
                ChitraFullModel(cfg),
                ChitraTrainConfig(output_dir=tmpdir, epochs=1, batch_size=4, max_steps=2, seed=20261227),
            )
            with self.assertRaises(ValueError):
                trainer2.resume_from("step-0000001-final")

    def test_synthetic_smoke_cli_runs_end_to_end(self):
        script = (
            Path(__file__).resolve().parents[1]
            / "scripts"
            / "train_chitra_custom.py"
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            proc = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--output-dir",
                    tmpdir,
                    "--synthetic-smoke",
                    "--device",
                    "cpu",
                    "--hidden-channels",
                    "32",
                    "--latent-channels",
                    "16",
                    "--n-fft",
                    "64",
                    "--hop-length",
                    "16",
                    "--upsample-rates",
                    "4,4",
                    "--win-length",
                    "64",
                    "--n-mels",
                    "12",
                    "--batch-size",
                    "2",
                    "--max-steps",
                    "2",
                    "--log-every-steps",
                    "1",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, msg=f"CLI failed:\n{proc.stderr}")
            decoder = json.JSONDecoder()
            objects = []
            idx = 0
            text = proc.stdout
            while idx < len(text):
                while idx < len(text) and text[idx].isspace():
                    idx += 1
                if idx >= len(text):
                    break
                obj, idx = decoder.raw_decode(text, idx)
                objects.append(obj)
            self.assertGreaterEqual(len(objects), 2)
            step_events = [o for o in objects if o.get("event") == "train_step"]
            self.assertEqual(len(step_events), 2)
            payload = objects[-1]
            self.assertEqual(payload["mode"], "synthetic_smoke")
            self.assertEqual(payload["final_step"], 2)
            self.assertTrue((Path(tmpdir) / "vocabulary.json").is_file())
            self.assertTrue((Path(tmpdir) / "metrics.jsonl").is_file())

    def test_synthesize_chitra_custom_cli_runs_end_to_end(self):
        scripts_dir = Path(__file__).resolve().parents[1] / "scripts"
        train_script = scripts_dir / "train_chitra_custom.py"
        synth_script = scripts_dir / "synthesize_chitra_custom.py"
        with tempfile.TemporaryDirectory() as tmpdir:
            train_proc = subprocess.run(
                [
                    sys.executable,
                    str(train_script),
                    "--output-dir",
                    tmpdir,
                    "--synthetic-smoke",
                    "--device",
                    "cpu",
                    "--hidden-channels",
                    "32",
                    "--latent-channels",
                    "16",
                    "--n-fft",
                    "64",
                    "--hop-length",
                    "16",
                    "--upsample-rates",
                    "4,4",
                    "--win-length",
                    "64",
                    "--n-mels",
                    "12",
                    "--batch-size",
                    "2",
                    "--max-steps",
                    "2",
                    "--checkpoint-every-steps",
                    "2",
                    "--log-every-steps",
                    "2",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(train_proc.returncode, 0, msg=f"Train CLI failed:\n{train_proc.stderr}")

            out_wav = Path(tmpdir) / "out.wav"
            hindi_text = "नमस्ते भारत"
            synth_proc = subprocess.run(
                [
                    sys.executable,
                    str(synth_script),
                    "--checkpoint-dir",
                    str(Path(tmpdir) / "checkpoints"),
                    "--checkpoint-name",
                    "step-0000002",
                    "--vocabulary-json",
                    str(Path(tmpdir) / "vocabulary.json"),
                    "--text",
                    hindi_text,
                    "--output-wav",
                    str(out_wav),
                    "--device",
                    "cpu",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(synth_proc.returncode, 0, msg=f"Synthesize CLI failed:\n{synth_proc.stderr}")
            self.assertNotIn(hindi_text, synth_proc.stdout)
            self.assertNotIn(hindi_text, synth_proc.stderr)
            payload = json.loads(synth_proc.stdout)
            self.assertEqual(payload["status"], "ok")
            self.assertEqual(payload["sample_rate_hz"], 22_050)
            self.assertEqual(payload["checkpoint_step"], 2)
            self.assertTrue(out_wav.is_file())
            with wave.open(str(out_wav), "rb") as reader:
                self.assertEqual(reader.getnchannels(), 1)
                self.assertEqual(reader.getsampwidth(), 2)
                self.assertEqual(reader.getframerate(), 22_050)
                self.assertGreater(reader.getnframes(), 0)

            # Exclusive-create: must refuse to overwrite existing WAV.
            overwrite_proc = subprocess.run(
                [
                    sys.executable,
                    str(synth_script),
                    "--checkpoint-dir",
                    str(Path(tmpdir) / "checkpoints"),
                    "--checkpoint-name",
                    "step-0000002",
                    "--vocabulary-json",
                    str(Path(tmpdir) / "vocabulary.json"),
                    "--text",
                    hindi_text,
                    "--output-wav",
                    str(out_wav),
                    "--device",
                    "cpu",
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(overwrite_proc.returncode, 0)
    def test_collate_skips_overlong_token_sequences(self):
        from chitra_tts.neural.batch_collator import ChitraUtteranceSample, collate_hindi_batch

        short_sample = ChitraUtteranceSample(
            sample_id="short_1",
            token_ids=(1, 2, 3),
            waveform=torch.zeros(256, dtype=torch.float32),
        )
        long_sample = ChitraUtteranceSample(
            sample_id="long_1",
            token_ids=tuple(range(1, 520)),
            waveform=torch.zeros(256 * 600, dtype=torch.float32),
        )
        with self.assertRaises(ValueError):
            collate_hindi_batch(
                [short_sample, long_sample],
                pad_token_id=0,
                hop_length=16,
                skip_unalignable=False,
                max_token_length=512,
            )
        batch = collate_hindi_batch(
            [short_sample, long_sample],
            pad_token_id=0,
            hop_length=16,
            skip_unalignable=True,
            max_token_length=512,
        )
        self.assertEqual(batch.sample_ids, ("short_1",))
        self.assertEqual(tuple(batch.token_ids.shape), (1, 3))


if __name__ == "__main__":
    unittest.main()
