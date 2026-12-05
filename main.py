"""The Proofreader — The Hundred-Play Pitch Jam.

Writes one original four-line game pitch to /output/entry.txt:
Name / Hook / Core loop / Why replay. Plain text, stdlib only.
"""

import os

PITCH = (
    "Name: The Proofreader\n"
    "Hook: You proofread a reality that keeps misprinting itself, and yesterday gravity was spelled gravy for an entire afternoon.\n"
    "Core loop: In the first thirty seconds a typo walks through your door, you catch it by its first letter, and strike it before it becomes law.\n"
    "Why replay: Each run misprints a new world from a hundred possible typos, and your corrections accumulate into a style guide the next world must obey, so the rules you write become the rules you play.\n"
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def validate(text):
    lines = text.strip().split("\n")
    if len(lines) != 4:
        raise ValueError("pitch must be exactly 4 lines, got %d" % len(lines))
    if len(text.split()) > 120:
        raise ValueError("pitch exceeds 120 words")
    if len(text) > 800:
        raise ValueError("pitch exceeds 800 characters")
    if not text.strip():
        raise ValueError("pitch must not be blank")


def main():
    validate(PITCH)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
