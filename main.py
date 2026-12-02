"""Entry for One-Star Reviews of Planet Earth.

A one-line 1-star review: gravity overperforms, the landlord
never fixes the weather, support went extinct. No respawn.
"""

import os

ENTRY_TEXT = "★☆☆☆☆. Gravity works too well, the landlord never fixes the weather, and customer support died out with the dinosaurs. Would not respawn."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
