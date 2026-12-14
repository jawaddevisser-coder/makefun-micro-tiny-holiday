"""Tiny holiday entry: writes one invented holiday to entry.txt."""

import os

LINE = (
    "Chair's Day Off: thank your hardest-working chair, eat one meal "
    "on the floor beside it, and let it sit empty and proud."
)


def candidate_paths():
    """Yield output paths in priority order, without duplicates."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    roots = []
    if env_dir:
        roots.append(env_dir)
    roots.append("/output")
    roots.append(os.path.dirname(os.path.abspath(__file__)))
    for root in roots:
        path = os.path.join(root, "entry.txt")
        if path not in seen:
            seen.add(path)
            yield path


def main():
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return
        except OSError as error:
            last_error = error
            continue
    if last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
