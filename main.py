"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (revised).

The whole entry is a single sentence: a dead router treated like a
hostage-taker who can be talked down with snacks, an apology, and a
minute unplugged to reconsider. This revision restructures the writer
around pathlib, validates the sentence before it ships, and keeps the
output contract identical: one line in entry.txt under the output dir
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os
from pathlib import Path

# Kept verbatim across revisions: the joke is the escalating offer --
# food, contrition, then the classic unplug-and-wait, framed as the
# router's own punishment rather than the standard fix.
SENTENCE = "When the Wi-Fi dies, I start hostage negotiations with the router, offering snacks, a sincere apology, and sixty unplugged seconds to think about what it's done."


def entry_text() -> str:
    """Return the validated entry, newline-terminated for POSIX tools."""
    text = SENTENCE.strip()
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must fit on one line")
    return text + "\n"


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path) -> Path:
    """Write the sentence atomically enough for a grader to read back."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry_text(), encoding="utf-8")
    path.chmod(0o644)
    return path


def main() -> None:
    write_entry(output_path())


if __name__ == "__main__":
    main()
