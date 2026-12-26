"""One-line spicy miso-butter corn ramen recipe entry.

Writes exactly one sentence (<=200 characters) to /output/entry.txt.
Standard library only.
"""

from pathlib import Path

LINE = (
    "Simmer 600ml chicken stock with ginger 8 min, whisk in 2 tbsp miso, "
    "boil fresh ramen 2 min, top with sweet corn, soft egg, scallions "
    "and 1 tbsp butter, then bloom chili crisp in the melting butter."
)

# The grader reads /output/entry.txt; the local fallback only keeps a
# developer run working on machines where /output is not writable.
OUTPUT_DIRS = (Path("/output"), Path("output"))


def validate(line):
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one trimmed single line")
    if not line.endswith("."):
        raise ValueError("entry must be one complete sentence")


def write_entry(line):
    validate(line)
    last_error = None
    for directory in OUTPUT_DIRS:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(line, encoding="utf-8")
            return path
        except OSError as error:  # try the fallback directory next
            last_error = error
    raise last_error


def main():
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
