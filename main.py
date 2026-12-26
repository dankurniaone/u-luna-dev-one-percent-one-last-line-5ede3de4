import os

LINE = (
    "Sorry, Leo. My last 1% sent Coach Sam your "
    "'too sick for training' texts and your burger-queue selfie. "
    "You look recovered."
)


def output_targets():
    seen = []
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    for folder in candidates:
        if folder:
            target = os.path.join(folder, "entry.txt")
            if target not in seen:
                seen.append(target)
    return seen


def write_line():
    for target in output_targets():
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_line()
