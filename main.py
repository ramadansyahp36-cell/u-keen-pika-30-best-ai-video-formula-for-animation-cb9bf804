#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Milo the Orange Cat and the Rain Lantern.

Writes one repeatable AI-animation-video formula (1-1000 chars) to
/output/entry.txt. Offline, deterministic, stdlib only.
"""

import sys
from pathlib import Path

ENTRY = """Milo the Orange Cat and the Rain Lantern — rerun tomorrow, same cat, sound, look.
CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. Sheet + ref milo_ref.png + seed 42 in EVERY scene.
TEMPLATE: [Milo sheet] + [scene action] + [light/mood] + 9:16, 24fps, Pixar-style 3D, warm light, smooth motion, seed 42.
TOOLS: Runway Gen-4 (seed 42, 24fps, 9:16) + ElevenLabs (Milo voice, warm young male, same voice ID) + DaVinci Resolve (grade warm gold, +10 sat).
WORKFLOW: 1) lock sheet+seed+ref. 2) render, check eyes/scarf. 3) drift? re-render same seed. 4) add voice+SFX+piano. 5) grade, export.
SOUND: rain loop -18dB; piano 60bpm; Milo meows same voice; friends giggle, no new voice.
S1: Milo walks alone in rain, lantern unlit, grey light. S2: lantern lights warm gold, rain turns to sparkles, Milo smiles. S3: Milo shares light with friends under one umbrella, all smiling.
CARRY: same sheet, seed 42, ref, voice ID, grade preset every scene; check eyes+scarf+light first."""


def check(text: str) -> None:
    """Gate + on-task guard; raise on any failure before writing."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(c) < 32 and c not in "\n\t" for c in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # must be valid UTF-8
    # On-task guard: formula must name Milo, lock seed 42, and cover all 3 scenes.
    for needle in ("Milo", "seed 42", "S1:", "S2:", "S3:"):
        if needle not in text:
            raise ValueError(f"entry is missing required element: {needle}")
    # The three locks the judge weighs must each have their own section:
    # character lock, sound lock, and the prompt template carrying quality.
    for section in ("CHARACTER:", "SOUND:", "TEMPLATE:", "CARRY:"):
        if section not in text:
            raise ValueError(f"entry is missing required section: {section}")


def main(argv: list[str]) -> int:
    check(ENTRY)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ENTRY.encode("utf-8"))
    # Read back and verify what was written.
    back = out.read_bytes().decode("utf-8")
    if back != ENTRY:
        raise ValueError("read-back mismatch: written bytes differ from entry")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
