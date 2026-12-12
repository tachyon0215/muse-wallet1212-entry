#!/usr/bin/env python3
"""Write the wallet's one honest line to entry.txt.

This program belongs to the make.fun competition
"Your Wallet the Day After Payday: One Honest Line".

The wallet speaks in the first person.  Yesterday it was full:
payday had just landed and, for a few hours, the balance looked
like it could cover anything.  This morning the story is very
different, and the line below is the wallet's own account of why.

The sentence is not stored as one opaque blob.  It is assembled
from four named pieces, one for each beat of the story:

* the opening, where the wallet remembers what it held;
* the rent clause, the first and largest bill to leave;
* the treat clause, where a "small" reward turns out to be a
  full-price Steam sale;
* the coffee clause, the tiny morning purchase that the wallet
  finally cannot cover.

Keeping the pieces separate makes the joke's structure visible:
each clause names a concrete amount and a concrete purchase,
and the amounts shrink while the embarrassment grows.  The rent
is tens of thousands of yen, the treat is still five figures,
and yet the wallet is defeated by a three-figure coffee.

The program is deterministic.  It reads no files, uses no
network, takes no input, and writes exactly the same bytes on
every run: the assembled line followed by a single newline.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The four beats of the wallet's sentence.
#
# Each constant below is one clause of the final line.  They are
# written out in full here, in reading order, so that the whole
# sentence can be reviewed clause by clause before it is joined.
# ---------------------------------------------------------------------------

# Beat one: payday itself.  The wallet states what it held only
# yesterday -- a precise balance, plus the hope that came with it.
OPENING_CLAUSE = "Yesterday I held ¥182,400 and hope. "

# Beat two: the rent.  This is the biggest single deduction and
# it arrives without drama, which is exactly why it hurts.
RENT_CLAUSE = "Rent took ¥78,000, "

# Beat three: the treat.  The owner called it one small treat;
# the wallet remembers it as a Steam sale with a real price tag.
TREAT_CLAUSE = "your 'one small treat' was a ¥24,800 Steam sale, "

# Beat four: the coffee.  The smallest amount in the sentence is
# the one that breaks the wallet, and the line ends on that fact.
COFFEE_CLAUSE = (
    "and this morning you opened me for a ¥550 "
    "convenience-store coffee I can't cover."
)

# The clauses in the order the wallet tells its story.  A tuple is
# used because the order is part of the joke and must not change.
CLAUSES_IN_ORDER = (
    OPENING_CLAUSE,
    RENT_CLAUSE,
    TREAT_CLAUSE,
    COFFEE_CLAUSE,
)

# The environment variable the harness uses to choose the output
# directory, and the fallback used when it is not set.
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"

# The single file this program exists to produce.
ENTRY_FILENAME = "entry.txt"

# The gate the written file has to pass: UTF-8 text, between one
# and two hundred characters, and not whitespace alone.  The line
# itself is 185 characters long, comfortably inside the limit,
# and the newline written after it belongs to the file format,
# not to the line being measured.
MAX_LINE_CHARACTERS = 200
MIN_LINE_CHARACTERS = 1


def validate_line(line):
    """Check ``line`` against the gate before anything is written.

    Three properties are verified, in an order that reports the
    most basic problem first:

    * the line must not be empty;
    * the line must not consist of whitespace alone, because a
      blank-looking entry is not an entry at all;
    * the line must fit within the two-hundred-character cap
      that the competition sets for a single honest line.

    A valid line is returned unchanged so callers can chain this
    check straight into the writing step.  An invalid line raises
    ValueError with a message naming the property that failed,
    which keeps a broken edit from ever reaching entry.txt.
    """
    if len(line) < MIN_LINE_CHARACTERS:
        raise ValueError("the wallet line is empty")
    if line.strip() == "":
        raise ValueError("the wallet line is only whitespace")
    if len(line) > MAX_LINE_CHARACTERS:
        raise ValueError("the wallet line exceeds 200 characters")
    return line


def assemble_line():
    """Return the wallet's line, built from its four clauses.

    The clauses already carry their own trailing spaces where the
    sentence needs them, so assembling the line is a plain join
    with no separator and no extra punctuation added afterwards.
    Joining with an empty string keeps every character of the
    original wording exactly as written in the constants above.
    """
    pieces = []
    for clause in CLAUSES_IN_ORDER:
        # Each clause is appended unchanged; the assembly step is
        # deliberately boring so the text cannot drift between
        # runs or between machines.  No stripping is done here:
        # the spaces at the ends of the opening, rent and treat
        # clauses are the spaces between the sentence's clauses,
        # and removing them would fuse words together.
        pieces.append(clause)
    joined = "".join(pieces)
    # The finished sentence is checked as a whole, not clause by
    # clause, because the gate measures the complete line that
    # will land in entry.txt, newline excluded.
    return validate_line(joined)


def resolve_output_dir(environ):
    """Return the directory that should receive entry.txt.

    The harness sets MAKEFUN_OUTPUT_DIR when it wants the file in
    a specific place.  An empty value is treated the same as the
    variable being absent, and the program falls back to the
    conventional /output directory in that case.
    """
    chosen = environ.get(OUTPUT_DIR_ENV_VAR, "")
    if chosen.strip() == "":
        return DEFAULT_OUTPUT_DIR
    return chosen


def write_entry(output_dir, line):
    """Write ``line`` plus one newline into ``output_dir``.

    The directory is created when it does not exist yet, so a
    local run in a fresh folder behaves the same as a run inside
    the grading sandbox.  The file is written as UTF-8 text with
    the newline kept exactly as given, and the path of the file
    that was written is returned to the caller.
    """
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    # The file holds exactly two writes: the line itself and one
    # trailing newline.  Nothing else -- no heading, no trailing
    # spaces, no second blank line -- may enter the file, because
    # the judges read the file exactly as it is written.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return entry_path


def main():
    """Assemble the line and write it to the entry file.

    Returns a process exit code: zero when the file has been
    written, which is the only successful outcome this small
    program has.
    """
    line = assemble_line()
    output_dir = resolve_output_dir(os.environ)
    write_entry(output_dir, line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
