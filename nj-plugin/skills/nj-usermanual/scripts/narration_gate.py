#!/usr/bin/env python3
"""narration_gate: check a user-manual narration file before any voice is paid for.

Input JSON, either shape:
  {"locale": "ar" | "en", "steps": [{"id": str, "text": str, "tts": str?, "seconds": float?}]}
  {"<step id>": {"text": str, "ttsAr": str?, "seconds": float?}, ...}   (locale from --locale or the file name, narration.ar.json)
  text     what the reader sees (PDF, captions): Arabic text must carry NO tashkeel
  tts      what the TTS reads (Arabic only): must be fully diacritised
  seconds  measured clip length, when known: pace must sit in the band

    python narration_gate.py narration.ar.json [--locale ar|en]
    python narration_gate.py --selftest

Prints one line per problem, then PASS (exit 0) or FAIL (exit 1).
"""
from __future__ import annotations

import json
import re
import sys

TASHKEEL = re.compile(r"[ً-ْٰ]")
ARABIC_LETTER = re.compile(r"[ء-ي]")
BAND = {"ar": (110, 120), "en": (140, 160)}
MIN_COVERAGE = 0.6  # TTS text: diacritics per Arabic letter (measured on 1,287 real lines: min 0.73)
MAX_VISIBLE = 0.15  # visible text: spelling marks only, such as tanween or a shadda (same lines: max 0.06)


def coverage(s: str) -> float:
    letters = len(ARABIC_LETTER.findall(s))
    return len(TASHKEEL.findall(s)) / letters if letters else 1.0


def wpm(s: str, seconds: float) -> float:
    return len(s.split()) / seconds * 60 if seconds > 0 else 0.0


def normalise(doc: dict, locale: str | None) -> dict:
    """Accept the step-keyed sidecar shape too: {"<id>": {"text", "ttsAr"}}."""
    if "steps" in doc:
        return doc
    steps = [{"id": k, "text": v.get("text", ""), "tts": v.get("ttsAr", v.get("tts", "")), "seconds": v.get("seconds")}
             for k, v in doc.items() if isinstance(v, dict) and "text" in v]
    return {"locale": locale or "ar", "steps": steps}


def check(doc: dict) -> list[str]:
    locale = doc.get("locale", "ar")
    lo, hi = BAND.get(locale, BAND["en"])
    problems = []
    for step in doc.get("steps", []):
        sid, text = step.get("id", "?"), step.get("text", "")
        if not text.strip():
            problems.append(f"{sid}: empty text")
            continue
        if locale == "ar":
            if coverage(text) > MAX_VISIBLE:
                problems.append(f"{sid}: visible text carries tashkeel (TTS input only)")
            tts = step.get("tts", "")
            if not tts:
                problems.append(f"{sid}: no tts text")
            elif coverage(tts) < MIN_COVERAGE:
                problems.append(f"{sid}: tts tashkeel coverage {coverage(tts):.2f} < {MIN_COVERAGE}")
        secs = step.get("seconds")
        if secs:
            pace = wpm(text, float(secs))
            if not lo <= pace <= hi:
                problems.append(f"{sid}: pace {pace:.0f} wpm outside {lo}-{hi}")
    return problems


def selftest() -> None:
    good = {"locale": "ar", "steps": [{"id": "a", "text": "اختر نوع الطلب", "tts": "اِخْتَرْ نَوْعَ الطَّلَبِ"}]}
    assert check(good) == [], check(good)
    assert any("visible text" in p for p in check({"locale": "ar", "steps": [{"id": "b", "text": "اِخْتَرْ", "tts": "اِخْتَرْ"}]}))
    assert any("no tts" in p for p in check({"locale": "ar", "steps": [{"id": "c", "text": "اختر"}]}))
    assert any("coverage" in p for p in check({"locale": "ar", "steps": [{"id": "d", "text": "اختر نوع", "tts": "اختر نوع"}]}))
    fast = {"locale": "en", "steps": [{"id": "e", "text": "one two three four five six", "seconds": 1}]}
    assert any("pace" in p for p in check(fast))
    ok_pace = {"locale": "en", "steps": [{"id": "f", "text": " ".join(["w"] * 25), "seconds": 10}]}
    assert check(ok_pace) == [], check(ok_pace)
    assert check({"locale": "ar", "steps": [{"id": "g", "text": "قدّم الطلب إلكترونياً", "tts": "قَدِّمِ الطَّلَبَ إِلِكْتْرُونِيًّا"}]}) == [], "spelling marks in visible text are allowed"
    keyed = normalise({"s1": {"text": "اختر نوع الطلب", "ttsAr": "اِخْتَرْ نَوْعَ الطَّلَبِ"}}, "ar")
    assert check(keyed) == [], check(keyed)
    print("selftest PASS")


def main(argv: list[str]) -> int:
    if argv[1:] == ["--selftest"]:
        selftest()
        return 0
    args = argv[1:]
    locale = None
    if "--locale" in args:
        i = args.index("--locale")
        locale = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1:
        print(__doc__)
        return 2
    if locale is None:
        m = re.search(r"\.(ar|en)\.json$", args[0])
        locale = m.group(1) if m else None
    with open(args[0], encoding="utf-8") as fh:
        problems = check(normalise(json.load(fh), locale))
    for p in problems:
        print(p)
    print("FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
