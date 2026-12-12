"""A loading screen tip for surviving everyday adult life.

Entry for make.fun's "Funniest Loading Screen Tip for Real Life
Wins": one sentence, at most 25 words and 160 characters, in a
real loading screen voice -- second person, short, a little fake
helpfulness, and one clean turn -- written to /output/entry.txt.

The chore here is deliberately small and exact: the fitted sheet.
Every adult knows the 3 a.m. version of losing that fight, waking
on one bare mattress corner because the elastic gave up hours
ago. The turn is the comparison that follows: not merely
uncomfortable, but a raccoon evicted from its own dumpster --
homeless inside the one place that was supposed to be home.
That single image carries the whole adult-life indignity, so
the tip needs no list of complaints around it.
"""

import os
import sys

# The tip itself, kept as one string so its length is exactly
# what the judge reads. It opens with the loading screen "Tip:"
# frame, gives the instruction in the imperative, then turns on
# the consequence: wrestle the sheet now, or be evicted by it
# at 3 a.m. Twenty-five words, one sentence, one turn.
TIP = (
    "Tip: Wrestle the fitted sheet on now, or wake at 3 a.m. "
    "sleeping on a bare mattress corner like a raccoon evicted "
    "from its dumpster."
)
# 132 characters and exactly 25 words: inside both caps, short
# enough that the raccoon still lands as the joke's final image.
# The word budget is spent on the scene, not on throat-clearing:
# no "remember to", no second chore, just sheet, corner, raccoon.

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160
MAX_WORDS = 25


def ensure_output_dir(directory):
    """Create the output directory if it is missing; ignore races."""
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        # The grader may pre-create /output; a failure here surfaces
        # honestly when the file itself is opened below.
        pass


def write_tip(path=OUTPUT_FILE, line=TIP):
    """Write the tip straight to its destination, world-readable.

    Writing directly (never via a private temp file) and chmod
    0644 keeps the entry readable by whatever user grades it.
    """
    ensure_output_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


def main():
    if not 1 <= len(TIP) <= MAX_CHARS:
        sys.exit("entry line must be 1-160 characters")
    if len(TIP.split()) > MAX_WORDS:
        sys.exit("entry must be at most 25 words")
    if "\n" in TIP:
        sys.exit("entry must be a single line")
    write_tip()
    return 0


if __name__ == "__main__":
    sys.exit(main())
