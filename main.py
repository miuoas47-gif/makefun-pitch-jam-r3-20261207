"""Granny's Last Heist: a four-line game pitch for The Hundred-Play Pitch Jam.

Running this program writes the pitch, exactly four lines and inside the
120-word / 800-character limits, to pitch.txt in the output directory.
The pitch is a fixed string: no input, no randomness, no network, so every
run produces byte-identical output.
"""

import os

PITCH = (
    "Name: Granny's Last Heist\n"
    "Hook: A retired cat burglar steals back her grandkids' confiscated "
    "toys from the world's most overprotected family reunion, one "
    "laser-pointer tripwire at a time.\n"
    "Core loop: In your first 30 seconds you case the living room, pocket "
    "the toy, and freeze whenever Grandpa's hearing aid beeps.\n"
    "Why replay: Every reunion reshuffles the house, the relatives, and "
    "the loot, and each rescued toy becomes a gadget - a slingshot, a "
    "smoke-bomb teddy, a remote-control getaway car - for the next job.\n"
)


def main() -> int:
    lines = PITCH.rstrip("\n").split("\n")
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert len(PITCH.split()) <= 120, "pitch must stay within 120 words"
    assert len(PITCH) <= 800, "pitch must stay within 800 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "pitch.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    os.chmod(path, 0o644)
    print(PITCH, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
