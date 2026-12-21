#!/usr/bin/env python3
"""Fragile Makes the Best Sound — one-line cat excuse for make.fun.

The bounty gate accepts UTF-8 text of 1 to 280 characters in
/output/entry.txt. This program writes exactly one line: the excuse
a cat gives for knocking something over, in the cat's own voice.

The joke turns on translation. The human thinks "careful, that's
fragile" is a warning that protects the object. The cat hears it as
a product review: fragile things are the ones worth knocking over,
because they make the best sound on the way down. The warning did
not fail to stop the cat — it is the reason the cat chose that
object, and the cat is not even slightly sorry about it.
"""

import os
import unicodedata
from pathlib import Path

# The line is assembled from its three comic beats so each step is
# visible and the joins can be validated before anything is written:
# the human's warning, the cat's translation of it, and the payoff
# that reveals why the object was chosen in the first place.
WARNING = "You said, 'Careful, that's fragile,'"
TRANSLATION = "which in cat translates to"
PAYOFF = "'this one makes the best sound.'"

LINE = f"{WARNING} {TRANSLATION} {PAYOFF}"

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> None:
    """Fail loudly if the line would break the bounty gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if not line.strip():
        raise ValueError("line must not be only white space")
    # No tabs, control characters, or doubled spaces from a careless
    # edit to one of the beats: the judge reads the line exactly as
    # written, so it has to arrive clean.
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("line must not contain control characters")
    if "  " in line:
        raise ValueError("line must not contain consecutive spaces")
    # Stricter gate hygiene, checked per code point (len() above
    # already counts code points, not UTF-8 bytes): the only
    # whitespace allowed anywhere is the plain ASCII space, so a
    # non-breaking space, tab substitute, or Unicode line/paragraph
    # separator (U+2028/U+2029) smuggled in by an editor fails here
    # instead of rendering as a phantom second line for the judge.
    # Likewise reject every Unicode "Other" category character
    # (control, format such as zero-width joiners or a BOM,
    # surrogates, private-use, unassigned) — none of them can be
    # part of a readable one-liner, and several would corrupt the
    # byte stream the gate decodes.
    for char in line:
        if char.isspace() and char != " ":
            raise ValueError(
                f"line contains non-ASCII whitespace U+{ord(char):04X}"
            )
        if unicodedata.category(char).startswith("C"):
            raise ValueError(
                f"line contains invisible character U+{ord(char):04X} "
                f"(category {unicodedata.category(char)})"
            )
    # Every space must separate two real words: splitting on the
    # single-space joins must yield no empty token, which catches
    # leading, trailing, and doubled spaces in one invariant even
    # if the checks above are ever reordered.
    if any(token == "" for token in line.split(" ")):
        raise ValueError("line contains an empty word between spaces")
    # The excuse must be unmistakable on a first read and the beats
    # must land in comic order: the warning first, the translation
    # second, and the "best sound" payoff last, because the twist
    # only works if the reader hears the warning the human way
    # before the cat reinterprets it.
    lowered = line.lower()
    positions = []
    for required in ("careful", "fragile", "translates", "best sound"):
        index = lowered.find(required)
        if index < 0:
            raise ValueError(f"line is missing required beat: {required!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("comic beats are out of order")
    line.encode("utf-8")  # gate requires UTF-8 text


def validate_beats() -> None:
    """Check the three beats assemble into LINE with nothing lost.

    Each beat must be non-empty, free of leading/trailing space, and
    joined by exactly one space, so a future edit to a single beat
    cannot silently introduce a doubled space or drop a word at a
    seam. The warning must open with the human speaking, and the
    payoff must close the line with a full stop inside the quote.
    """
    beats = (WARNING, TRANSLATION, PAYOFF)
    for beat in beats:
        if not beat or beat != beat.strip():
            raise ValueError(f"beat is empty or padded: {beat!r}")
    if " ".join(beats) != LINE:
        raise ValueError("beats do not assemble into the final line")
    if not WARNING.startswith("You said,"):
        raise ValueError("warning must open with the human speaking")
    if not LINE.endswith(".'"):
        raise ValueError("line must end with the quoted payoff")


def output_path() -> Path:
    """Resolve the output file the way the grader expects.

    MAKEFUN_OUTPUT_DIR wins when set to a non-blank value; otherwise
    the program writes to /output/entry.txt. It never writes inside
    the repository, which the grader mounts read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir).expanduser() / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(path: Path, line: str) -> None:
    """Write the line atomically, then prove the file on disk is it.

    The bytes go to a sibling temp file first and are moved into
    place with os.replace, so a crash mid-write can never leave a
    truncated entry.txt for the gate to judge. After the replace,
    the file is read back and checked three ways: exact byte
    equality with the UTF-8 encoding (which also proves there is
    no trailing newline and no BOM), a strict UTF-8 decode, and a
    full re-validation of the decoded text — the gate judges the
    file, not our intention, so any surprise must fail here.
    """
    expected = line.encode("utf-8", errors="strict")
    tmp_path = path.with_name(path.name + ".tmp")
    try:
        with open(tmp_path, "wb") as handle:
            handle.write(expected)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    written = path.read_bytes()
    if written != expected:
        raise OSError(f"written entry does not match expected bytes: {path}")
    if written.startswith(b"\xef\xbb\xbf") or written.endswith((b"\n", b"\r")):
        raise OSError(f"written entry has a BOM or trailing newline: {path}")
    validate(written.decode("utf-8", errors="strict"))


def main() -> None:
    validate_beats()
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    write_entry(path, LINE)


if __name__ == "__main__":
    main()
