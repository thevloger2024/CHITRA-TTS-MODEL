#!/usr/bin/env python3
"""Generate phonetic coverage prompts for the consenting ASSET-007 Hindi speaker."""
from __future__ import annotations
import argparse
from pathlib import Path
from chitra_tts.language.hindi_inventory import (
    VOWELS, CONSONANT_ROWS, NUKTA, COMMON_CONJUNCTS, MATRA_SIGNS,
    barakhadi_syllables,
)

def build() -> str:
    lines = [
        "# CHITRA Hindi Female Recording Script",
        "",
        "Read naturally in the same female speaker's own Hindi voice. Do not imitate another voice.",
        "Record clean lossless WAV, exact transcript per take, steady microphone distance, no effects.",
        "",
        "## Independent vowels", " ".join(VOWELS), "",
        "## Consonant groups",
    ]
    for group, letters in CONSONANT_ROWS.items():
        lines.append(group + ": " + " ".join(letters))
    lines += ["", "## Nukta forms", " ".join(NUKTA), "",
              "## Matras", " ".join(MATRA_SIGNS), "",
              "## Conjuncts", " ".join(COMMON_CONJUNCTS), "",
              "## Barakhadi"]
    matrix = barakhadi_syllables()
    for start in range(0, len(matrix), 11):
        lines.append(" ".join(matrix[start:start + 11]))
    lines += [
        "", "## Natural sentences",
        "आज मौसम साफ़ है और हवा हल्की चल रही है।",
        "कृपया धीरे-धीरे बोलिए, ताकि हर शब्द स्पष्ट सुनाई दे।",
        "मुझे हिंदी के सभी अक्षरों और मात्राओं का सही उच्चारण करना है।",
        "किताब, विद्यालय, प्रश्न, क्षमा, त्रिकोण, ज्ञान और श्रद्धा।",
        "क़लम, ख़बर, ग़ज़ल, ज़रूरत, फ़ोन, सड़क और पढ़ाई।",
        "नमस्ते, आप कैसे हैं? आज हम एक नई कहानी सुनेंगे।",
        "", "Keep each section separate. Include exact words and matching audio filename.",
        "This script checks coverage; natural varied sentences are still required.",
    ]
    return "\n".join(lines) + "\n"

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, default=Path("private_voice/ASSET-007_hindi_female_script.md"))
    args = p.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build(), encoding="utf-8")
    print("Created", args.output, "with", len(barakhadi_syllables()), "barakhadi prompts")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
