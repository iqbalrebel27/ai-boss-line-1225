"""Humans Don't Ship With a Dial — one line to get hired by an AI boss."""

import os

TEXT = "Hire me: too creative? Lower my temperature — humans don't ship with a dial."


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.extend(["/output/entry.txt", "output/entry.txt", "entry.txt"])
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main():
    for path in candidate_paths():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
        except Exception:
            pass
    print(TEXT)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        try:
            print(TEXT)
        except Exception:
            pass
    raise SystemExit(0)
