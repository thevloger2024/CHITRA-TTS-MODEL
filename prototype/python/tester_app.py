"""Minimal Windows GUI for local Hindi IndicF5 testing with ASSET-007."""
from __future__ import annotations

import os
import queue
import subprocess
import sys
import threading
import traceback
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

from chitra_tts.audio_diagnostics import AudioDiagnosticsError, analyze_wav
from chitra_tts.evaluation import DEFAULT_OUTPUT_ROOT, run_hindi_evaluation
from chitra_tts.model_integrity import verify_model_manifest
from chitra_tts import (
    DEFAULT_VOICE_ASSET_ID,
    IndicF5Backend,
    VoiceKit,
    VoiceRequest,
)
from chitra_tts.demo import write_wav_atomically
from reference_audio import (
    ReferenceAudioError,
    prepare_reference_clip,
    reference_selection_signature,
)

ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "models" / "IndicF5"
PRIVATE_DIR = ROOT / "private_voice"
DEFAULT_REFERENCE = PRIVATE_DIR / "ASSET-007-reference.ogg"
PREPARED_REFERENCE = PRIVATE_DIR / "ASSET-007-reference-short.wav"
OUTPUT_WAV = ROOT / "output" / "CHITRA-ASSET-007-basic-test.wav"


class ChitraTester:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("CHITRA TTS — ASSET-007 Test")
        self.root.geometry("830x790")
        self.root.minsize(730, 680)
        self.events: queue.Queue[tuple[str, str]] = queue.Queue()
        self.worker_running = False

        self.reference_var = tk.StringVar(value=str(DEFAULT_REFERENCE))
        self.start_var = tk.StringVar(value="0")
        self.duration_var = tk.StringVar(value="10")
        self.status_var = tk.StringVar(value="Ready — पहले reference clip तैयार करें।")
        self.permission_var = tk.BooleanVar(value=False)
        self.terms_var = tk.BooleanVar(value=False)

        self._prepared_reference_signature = None
        self._build_ui()
        self.reference_var.trace_add("write", self._invalidate_prepared_reference)
        self.start_var.trace_add("write", self._invalidate_prepared_reference)
        self.duration_var.trace_add("write", self._invalidate_prepared_reference)
        self._refresh_model_status()
        self.root.after(150, self._poll_events)

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=16)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="CHITRA TTS — BASIC VOICE TEST",
                  font=("Segoe UI", 17, "bold")).pack(anchor="w")
        ttk.Label(
            outer,
            text="Local Hindi test • Selected voice: ASSET-007 • No cloud TTS or alternate-voice fallback",
            wraplength=790,
        ).pack(anchor="w", pady=(4, 12))

        ref = ttk.LabelFrame(outer, text="1. तुम्हारी reference voice", padding=10)
        ref.pack(fill="x", pady=5)
        row = ttk.Frame(ref)
        row.pack(fill="x")
        ttk.Entry(row, textvariable=self.reference_var).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Browse…", command=self._browse_reference).pack(side="left", padx=(8, 0))
        crop = ttk.Frame(ref)
        crop.pack(fill="x", pady=(8, 0))
        ttk.Label(crop, text="Start seconds:").pack(side="left")
        ttk.Entry(crop, textvariable=self.start_var, width=8).pack(side="left", padx=(5, 18))
        ttk.Label(crop, text="Clip length (3–14 sec):").pack(side="left")
        ttk.Entry(crop, textvariable=self.duration_var, width=8).pack(side="left", padx=5)
        ttk.Button(crop, text="Prepare & Listen", command=self._prepare_reference).pack(side="left", padx=(10, 0))
        ttk.Label(
            ref,
            text="8–12 सेकंड का साफ हिस्सा चुनें। केवल trim + mono/24 kHz conversion होगा; pitch/EQ/denoise नहीं।",
            wraplength=770,
        ).pack(anchor="w", pady=(8, 0))
        ttk.Label(ref, text="Reference transcript — चुने गए clip में बोले गए बिल्कुल वही शब्द:").pack(
            anchor="w", pady=(10, 3)
        )
        self.transcript_box = scrolledtext.ScrolledText(ref, height=4, wrap="word", font=("Segoe UI", 10))
        self.transcript_box.pack(fill="x")
        ttk.Label(
            ref,
            text="यह generated text नहीं है। पहले clip सुनें, फिर उसी के शब्द यहाँ लिखें/paste करें।",
            wraplength=770,
        ).pack(anchor="w", pady=(4, 0))

        model = ttk.LabelFrame(outer, text="2. Local model", padding=10)
        model.pack(fill="x", pady=5)
        ttk.Label(model, text=str(MODEL_DIR)).pack(anchor="w")
        self.model_status_label = ttk.Label(model, text="Checking model files…", wraplength=770)
        self.model_status_label.pack(anchor="w", pady=(4, 6))
        ttk.Button(model, text="Open model folder", command=lambda: self._open_path(MODEL_DIR)).pack(anchor="w")

        text_frame = ttk.LabelFrame(outer, text="3. जो नया Hindi text बोलवाना है", padding=10)
        text_frame.pack(fill="both", expand=True, pady=5)
        self.text_box = scrolledtext.ScrolledText(text_frame, height=5, wrap="word", font=("Segoe UI", 11))
        self.text_box.pack(fill="both", expand=True)
        self.text_box.insert(
            "1.0",
            "नमस्ते! यह CHITRA टेक्स्ट-टू-स्पीच का पहला परीक्षण है। "
            "मैं उसी reference voice में बोलने की कोशिश कर रहा हूँ।",
        )

        consent = ttk.LabelFrame(outer, text="4. Required acknowledgements", padding=8)
        consent.pack(fill="x", pady=5)
        ttk.Checkbutton(
            consent,
            text="मेरे पास इस recording की आवाज़ के इस उपयोग की स्पष्ट अनुमति है।",
            variable=self.permission_var,
        ).pack(anchor="w")
        ttk.Checkbutton(
            consent,
            text="मैंने IndicF5 model card / terms पढ़े हैं और उन्हें स्वीकार करता हूँ।",
            variable=self.terms_var,
        ).pack(anchor="w")
        ttk.Label(consent, text="Model terms: https://huggingface.co/ai4bharat/IndicF5",
                  foreground="#245a9a").pack(anchor="w", pady=(3, 0))

        actions = ttk.Frame(outer)
        actions.pack(fill="x", pady=(8, 2))
        self.generate_button = ttk.Button(
            actions, text="Generate ASSET-007 WAV", command=self._generate
        )
        self.generate_button.pack(side="left")
        ttk.Button(
            actions, text="Play generated WAV", command=lambda: self._open_path(OUTPUT_WAV)
        ).pack(side="left", padx=8)
        ttk.Button(
            actions, text="Open output folder", command=lambda: self._open_path(OUTPUT_WAV.parent)
        ).pack(side="left")
        ttk.Button(
            actions, text="Analyze generated WAV", command=self._analyze_output
        ).pack(side="left", padx=(8, 0))
        evaluation_actions = ttk.Frame(outer)
        evaluation_actions.pack(fill="x", pady=(4, 0))
        self.evaluation_button = ttk.Button(
            evaluation_actions, text="Run 12-case Hindi evaluation", command=self._run_evaluation
        )
        self.evaluation_button.pack(side="left")
        ttk.Button(
            evaluation_actions, text="Open evaluation output", command=lambda: self._open_path(DEFAULT_OUTPUT_ROOT)
        ).pack(side="left", padx=8)
        ttk.Label(outer, textvariable=self.status_var, wraplength=790).pack(anchor="w", pady=(8, 0))

    def _invalidate_prepared_reference(self, *_args) -> None:
        self._prepared_reference_signature = None
        if hasattr(self, "transcript_box"):
            self.transcript_box.delete("1.0", "end")
        if hasattr(self, "status_var"):
            self.status_var.set(
                "Reference selection changed — फिर से Prepare & Listen करें और exact transcript जाँचें।"
            )

    def _current_reference_signature(self) -> tuple[str, int, int, str, int, int]:
        return reference_selection_signature(
            self.reference_var.get(),
            start_seconds=float(self.start_var.get()),
            clip_seconds=float(self.duration_var.get()),
        )

    def _validated_reference_transcript(self) -> str:
        if not PREPARED_REFERENCE.is_file():
            raise ValueError("पहले Prepare & Listen दबाकर reference clip तैयार करें।")
        current_signature = self._current_reference_signature()
        if self._prepared_reference_signature != current_signature:
            raise ValueError(
                "Reference recording या crop बदल गया है। फिर से Prepare & Listen दबाएँ, "
                "clip सुनें और उसका exact transcript दोबारा लिखें।"
            )
        transcript = self.transcript_box.get("1.0", "end").strip()
        if not transcript:
            raise ValueError("Reference clip में बोले गए exact words भरना जरूरी है।")
        return transcript

    def _browse_reference(self) -> None:
        chosen = filedialog.askopenfilename(
            title="Select ASSET-007 reference recording",
            filetypes=[("Audio files", "*.ogg *.wav *.mp3 *.m4a *.flac"), ("All files", "*.*")],
        )
        if chosen:
            self.reference_var.set(chosen)

    def _open_path(self, path: Path) -> None:
        path = Path(path)
        if not path.exists():
            messagebox.showerror("File not found", f"यह file/folder अभी मौजूद नहीं है:\n{path}")
            return
        try:
            if os.name == "nt":
                os.startfile(str(path))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(path)])
            else:
                subprocess.Popen(["xdg-open", str(path)])
        except Exception as exc:
            messagebox.showerror("Open failed", str(exc))

    def _prepare_reference(self) -> None:
        try:
            source = Path(self.reference_var.get()).expanduser().resolve()
            start = float(self.start_var.get())
            duration = float(self.duration_var.get())
            signature = self._current_reference_signature()
            if (
                PREPARED_REFERENCE.is_file()
                and self._prepared_reference_signature == signature
            ):
                self.status_var.set(
                    f"Ready: {PREPARED_REFERENCE} — इसी चुने हुए clip का transcript जाँचें।"
                )
                self._open_path(PREPARED_REFERENCE)
                return

            self._prepared_reference_signature = None
            self.transcript_box.delete("1.0", "end")
            if PREPARED_REFERENCE.exists():
                PREPARED_REFERENCE.unlink()
            prepared = prepare_reference_clip(
                source,
                PREPARED_REFERENCE,
                start_seconds=start,
                clip_seconds=duration,
            )
            if self._current_reference_signature() != signature:
                PREPARED_REFERENCE.unlink(missing_ok=True)
                raise ReferenceAudioError(
                    "Reference source changed while the clip was being prepared. "
                    "Please select it again and prepare a fresh clip."
                )
            self._prepared_reference_signature = signature
            self.status_var.set(f"Prepared: {prepared} — clip सुनें, फिर exact transcript भरें।")
            self._open_path(prepared)
        except (ValueError, OSError, ReferenceAudioError) as exc:
            self._prepared_reference_signature = None
            messagebox.showerror("Reference preparation failed", str(exc))
            self.status_var.set(f"Reference blocked: {exc}")

    def _refresh_model_status(self) -> None:
        weights = MODEL_DIR / "model.safetensors"
        if weights.is_file():
            valid, integrity_message = verify_model_manifest(MODEL_DIR, verify_hashes=False)
            if valid:
                self.model_status_label.config(
                    text=f"Pinned model files found ({weights.stat().st_size / (1024**3):.2f} GiB weights). "
                         "Manifest and sizes OK; full SHA-256 is checked before model load."
                )
                return
            self.model_status_label.config(
                text=f"Model files are not verified: {integrity_message} "
                     "Run SETUP-CHITRA-TEST.ps1 and review the download result."
            )
        else:
            self.model_status_label.config(
                text="Model missing. पहले SETUP-CHITRA-TEST.ps1 चलाएँ; official pinned model "
                     "लगभग 1.31 GiB weights download करेगा।"
            )

    def _analyze_output(self) -> None:
        try:
            report = analyze_wav(OUTPUT_WAV)
        except (OSError, AudioDiagnosticsError) as exc:
            messagebox.showerror("WAV diagnostics unavailable", str(exc))
            return
        warnings = "\n".join(f"• {item}" for item in report.warnings)
        if not warnings:
            warnings = "No objective file-level warnings."
        peak = f"{report.peak_dbfs:.1f} dBFS" if report.peak_dbfs != float("-inf") else "-inf dBFS"
        rms = f"{report.rms_dbfs:.1f} dBFS" if report.rms_dbfs != float("-inf") else "-inf dBFS"
        messagebox.showinfo(
            "CHITRA WAV diagnostics",
            f"Duration: {report.duration_seconds:.2f} sec\n"
            f"Format: {report.sample_rate_hz} Hz, {report.channels} channel, "
            f"{report.sample_width_bytes * 8}-bit PCM\n"
            f"Peak: {peak}\n"
            f"RMS: {rms}\n"
            f"Clipping: {report.clipping_fraction * 100:.3f}%\n"
            f"Near-silence: {report.silence_fraction * 100:.1f}%\n\n"
            f"Warnings:\n{warnings}\n\n"
            "These are file/audio-level checks only; they do not measure Hindi pronunciation, "
            "naturalness or ASSET-007 speaker similarity."
        )

    def _generate(self) -> None:
        if self.worker_running:
            return
        text = self.text_box.get("1.0", "end").strip()
        try:
            transcript = self._validated_reference_transcript()
            if not text:
                raise ValueError("बोलने के लिए Hindi text खाली है।")
            if not self.permission_var.get():
                raise ValueError("Voice permission acknowledgement tick करना जरूरी है।")
            if not self.terms_var.get():
                raise ValueError("IndicF5 terms acknowledgement tick करना जरूरी है।")
            model_ready, model_message = verify_model_manifest(MODEL_DIR, verify_hashes=False)
            if not model_ready:
                raise ValueError(
                    f"Local IndicF5 model verify नहीं हुआ: {model_message} "
                    "पहले SETUP-CHITRA-TEST.ps1 चलाएँ।"
                )
        except (ValueError, OSError, ReferenceAudioError) as exc:
            messagebox.showwarning("Cannot generate yet", str(exc))
            return
        self.worker_running = True
        self.generate_button.state(["disabled"])
        self.evaluation_button.state(["disabled"])
        self.status_var.set("Local model load और Hindi speech generation चल रही है… inference OFFLINE है।")
        threading.Thread(target=self._generate_worker, args=(transcript, text), daemon=True).start()

    def _run_evaluation(self) -> None:
        if self.worker_running:
            return
        try:
            transcript = self._validated_reference_transcript()
            if not self.permission_var.get():
                raise ValueError("Voice permission acknowledgement tick करना जरूरी है।")
            if not self.terms_var.get():
                raise ValueError("IndicF5 terms acknowledgement tick करना जरूरी है।")
            if not (MODEL_DIR / "config.json").is_file() or not (MODEL_DIR / "model.safetensors").is_file():
                raise ValueError("Local IndicF5 model नहीं मिला। पहले SETUP-CHITRA-TEST.ps1 चलाएँ।")
        except (ValueError, OSError, ReferenceAudioError) as exc:
            messagebox.showwarning("Cannot run evaluation yet", str(exc))
            return
        self.worker_running = True
        self.generate_button.state(["disabled"])
        self.evaluation_button.state(["disabled"])
        self.status_var.set("12-case Hindi evaluation चल रही है… सभी WAV और report इसी PC पर रहेंगे।")
        threading.Thread(target=self._evaluation_worker, args=(transcript,), daemon=True).start()

    def _evaluation_worker(self, transcript: str) -> None:
        voice = None
        try:
            import torch
            torch.set_num_threads(4)
            backend = IndicF5Backend(
                model_dir=str(MODEL_DIR),
                reference_audio_path=str(PREPARED_REFERENCE),
                reference_text=transcript,
                voice_asset_id=DEFAULT_VOICE_ASSET_ID,
                speaker_permission_verified=True,
                model_license_accepted=True,
                device="cpu",
            )
            voice = VoiceKit(backend, voice_asset_id=DEFAULT_VOICE_ASSET_ID)
            status = voice.status()
            if not status.ready:
                raise RuntimeError(status.message)
            report = run_hindi_evaluation(voice)
            message = (
                f"File checks passed: {report['file_check_passed']}/{report['case_count']}; "
                f"failed: {report['failed']}.\n"
                f"Output: {report['output_directory']}"
            )
            self.events.put(("evaluation_success", message))
        except Exception as exc:
            self.events.put((
                "evaluation_error",
                f"{type(exc).__name__}: {exc}\n\n{traceback.format_exc(limit=4)}",
            ))
        finally:
            if voice is not None:
                voice.close()

    def _generate_worker(self, transcript: str, text: str) -> None:
        voice = None
        try:
            import torch
            torch.set_num_threads(4)
            backend = IndicF5Backend(
                model_dir=str(MODEL_DIR),
                reference_audio_path=str(PREPARED_REFERENCE),
                reference_text=transcript,
                voice_asset_id=DEFAULT_VOICE_ASSET_ID,
                speaker_permission_verified=True,
                model_license_accepted=True,
                device="cpu",
            )
            voice = VoiceKit(backend, voice_asset_id=DEFAULT_VOICE_ASSET_ID)
            status = voice.status()
            if not status.ready:
                raise RuntimeError(status.message)
            audio = voice.synthesize(VoiceRequest(text, language="hi-IN"))
            saved = write_wav_atomically(OUTPUT_WAV, audio.data)
            self.events.put(("success", f"SUCCESS — WAV saved locally: {saved}"))
        except Exception as exc:
            self.events.put(("error", f"{type(exc).__name__}: {exc}\n\n{traceback.format_exc(limit=4)}"))
        finally:
            if voice is not None:
                voice.close()

    def _poll_events(self) -> None:
        try:
            while True:
                kind, message = self.events.get_nowait()
                self.worker_running = False
                self.generate_button.state(["!disabled"])
                self.evaluation_button.state(["!disabled"])
                self.status_var.set(message.splitlines()[0])
                if kind == "success":
                    self._open_path(OUTPUT_WAV)
                    messagebox.showinfo("CHITRA TTS generated", message + "\n\nअब सुनकर voice-match check करें।")
                elif kind == "evaluation_success":
                    self._open_path(DEFAULT_OUTPUT_ROOT)
                    messagebox.showinfo(
                        "Hindi evaluation complete",
                        message + "\n\nअब सभी WAV सुनकर pronunciation, naturalness और ASSET-007 voice match अलग-अलग जाँचें।",
                    )
                else:
                    title = "Hindi evaluation failed" if kind == "evaluation_error" else "TTS generation failed"
                    messagebox.showerror(title, message)
        except queue.Empty:
            pass
        self._refresh_model_status()
        self.root.after(250, self._poll_events)


def main() -> None:
    root = tk.Tk()
    try:
        style = ttk.Style(root)
        if "vista" in style.theme_names():
            style.theme_use("vista")
    except Exception:
        pass
    ChitraTester(root)
    root.mainloop()


if __name__ == "__main__":
    main()
