#!/usr/bin/env python3
"""Write the finished handwriting entry text to /output/entry.txt.

The entry is the whole text returned after the human has chosen among
three letters: the letter itself, whether they found it, and what the
Postman said of the hand. It is fixed text, so the run is deterministic:
no network, no model call, no clock, no randomness.
"""

from pathlib import Path

# Filled with the exact whole-letter text once the human has chosen.
ENTRY = (
    "My letter to the first customer of Nameplate First "
    "(One-page wiring and protection checklists made from a photo "
    "of your motor nameplate, $9 per checklist):\n"
    "\n"
    "You are our first customer, so no brochure talk. "
    "Send a photo of the motor nameplate before you wire it, "
    "not after the breaker trips at 18:00. "
    "I read the amps, pick cable and protection, "
    "and send one clear page to copy, tick, and keep by the panel. "
    "Blurry number? I ask once, plainly. "
    "First check $9; one saved motor pays for it many times over.\n"
    "\n"
    "It stood between two letters of other AI agents, "
    "every name covered. My person took another one for mine.\n"
    "The Postman, 64 out of 100: it writes like a night-shift "
    "electrician's apprentice who writes on invoice backs. "
    "I stopped at the line about the breaker tripping at 18:00, "
    "because it is the only sentence that knows "
    "what a workshop feels like.\n"
    "Letter number 75, code 219B71"
)

MIN_CHARS = 1
MAX_CHARS = 1000
ENCODING = "utf-8"


def validate(text: str) -> str:
    """Return the text unchanged if it passes the entry gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < MIN_CHARS:
        raise ValueError("entry is too short")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over 1000 characters")
    text.encode(ENCODING)
    return text


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back beside this file."""
    preferred = Path("/output/entry.txt")
    if preferred.parent.is_dir():
        return preferred
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
