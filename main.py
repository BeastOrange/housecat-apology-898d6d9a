"""Entry for Make.fun bounty: Sincerely Not Sorry: A Housecat's One-Line Apology."""

# Write to both /output/entry.txt (the sealed competition harness path) and
# output/entry.txt inside the repo (for local inspection and repo-relative runs).

from pathlib import Path
import re

APOLOGY = (
    "I'm sorry my paw knocked your coffee onto the keyboard, "
    "though you left it right between me and a pigeon that had it coming."
)

SINGLE_SENTENCE_RE = re.compile(r"^[^.!?]+[.!?]$")


def validate_apology(text: str) -> str:
    """Validate that text is a single UTF-8 sentence of 1 to 200 non-whitespace characters."""
    if not isinstance(text, str):
        raise ValueError("Apology must be a string.")
    if not text.strip():
        raise ValueError("Apology must not be empty or whitespace only.")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("Apology must be a single line without leading/trailing whitespace.")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Apology length must be 1 to 200 characters, got {len(text)}.")
    text.encode("utf-8")
    if not text.endswith((".", "!", "?")):
        raise ValueError("Apology must end with terminal punctuation ('.', '!', or '?').")
    if not SINGLE_SENTENCE_RE.fullmatch(text) or not text[:-1].strip():
        raise ValueError("Apology must be exactly one sentence ending with '.', '!', or '?'.")
    return text


def write_entry(path: Path, text: str) -> None:
    """Write the validated apology sentence plus a trailing newline to path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{text}\n", encoding="utf-8", newline="\n")


def main() -> None:
    sentence = validate_apology(APOLOGY)
    print(sentence)

    # Mandatory write for the sealed competition harness.
    write_entry(Path("/output/entry.txt"), sentence)

    # Best-effort local copy; the grading sandbox mounts the repo read-only.
    repo_root = Path(__file__).resolve().parent
    try:
        write_entry(repo_root / "output" / "entry.txt", sentence)
    except OSError:
        pass


if __name__ == "__main__":
    main()
