"""One Percent, One Last Line: writes the entry line to entry.txt."""

import os

# The phone spends its final percent on one act of honesty: deleting the
# dating photo whose catch was never Jake's to claim.
LINE_PARTS = [
    "I spent my last 1% deleting Jake's dating photo",
    "\u2014 the one where his dad is crouched behind him, holding the fish.",
]
LINE = " ".join(LINE_PARTS)
assert 1 <= len(LINE) <= 159, f"entry line out of gate range: {len(LINE)}"


def output_dirs_in_priority_order():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    dirs = []
    if env_dir:
        dirs.append(env_dir)
    dirs.extend(["/output", "./output"])
    return dirs


def main():
    for directory in output_dirs_in_priority_order():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            print(f"wrote {path} ({len(LINE)} chars)")
            return
        except OSError as exc:
            print(f"skip {directory}: {exc}")
    raise SystemExit("no writable output directory found")


if __name__ == "__main__":
    main()
