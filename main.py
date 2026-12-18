import os
import shutil

LINE = (
    "Darlings, Sunday roast at 1 sharp. Latecomers go in my will "
    "under 'miscellaneous.' Love, Nan x"
)


def output_dir():
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_children(path):
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        return
    for name in os.listdir(path):
        child = os.path.join(path, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    target = output_dir()
    clear_children(target)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
