"""Write the one-line excuse to the output file."""
from os import environ
from pathlib import Path

# One plan, one casualty, no follow-up questions.
EXCUSE = "Terraform said \"1 to destroy.\" I didn't ask which one. It was checkout."


def main() -> int:
    chosen = environ.get("MAKEFUN_OUTPUT_DIR")
    roots = [Path(chosen)] if chosen else []
    roots.append(Path("/output"))
    for root in roots:
        try:
            root.mkdir(parents=True, exist_ok=True)
            (root / "entry.txt").write_text(EXCUSE, encoding="utf-8")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
