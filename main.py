"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence giving the plan for when the Wi-Fi dies
completely to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
"""

import os

LINE = (
    "When the Wi-Fi dies, I start hostage negotiations with the router, "
    "offering snacks, a sincere apology, and sixty unplugged seconds "
    "to think about what it's done."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
