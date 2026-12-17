"""Write the bounty entry to the coordinator's required output path."""

import os
import tempfile


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 800

ENTRY = """Libre-inspired kitchen perfume, 30 g bottle (original blend)
Top: lavender 1.4 g, mandarin 0.9 g, blackcurrant 0.2 g, petitgrain 0.5 g
Heart: orange blossom 0.8 g, jasmine 0.6 g, lavender 0.4 g
Base: musk 0.5 g, vanilla 0.5 g, cedar 0.4 g, ambergris-style ambroxan 0.2 g
Perfumer's alcohol 23.6 g
1) Add base, then heart, then top oils to a clean glass bottle; swirl 30 seconds.
2) Pour in the alcohol, cap, and shake gently.
3) Rest in a dark cupboard 14 days, shaking once daily; strain if cloudy.
Safety: patch-test one drop on your inner elbow and wait 24 hours before wearing."""


def validate_entry(entry):
    """Reject an empty or over-limit entry before writing it."""
    if not entry:
        raise ValueError("Entry must not be empty.")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters.")


def write_entry(entry):
    """Write the entry exactly as provided, without adding a newline."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="", dir=OUTPUT_DIR, delete=False
    ) as output_file:
        output_file.write(entry)
        temp_path = output_file.name
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, OUTPUT_PATH)


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
