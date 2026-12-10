"""Baccarat Rouge 540 at-home recipe entry.

Writes the 944-character inspired-by perfume recipe to the output path
the grader provides (MAKEFUN_OUTPUT_DIR, OUTPUT_PATH, an argv directory,
or /output/entry.txt). The recipe text itself is fixed.
"""

import os
import sys

ENTRY = (
    "Baccarat Rouge 540 at home \u2014 an inspired-by blend (10 ml, ~20% parfum).\n"
    "\n"
    "You need: saffron tincture, jasmine absolute, amberwood oil, ambergris tincture (or ambroxan), fir balsam absolute, cedarwood oil, sugar-cane absolute, oakmoss absolute, perfumer's alcohol, a 10 ml amber glass bottle, a pipette. Buy them from online perfumery suppliers (Perfumer's Apprentice, Eden Botanicals).\n"
    "\n"
    "Blend in order: 2 drops saffron, 4 drops jasmine, 3 drops amberwood, 2 drops ambergris, 2 drops fir balsam, 3 drops cedarwood, 1 drop sugar cane, 6 drops ambroxan (10%), 1 drop oakmoss. Swirl gently after each drop.\n"
    "\n"
    "Top up to 10 ml with perfumer's alcohol. Macerate 4 weeks in a cool dark cupboard, swirling once a week. It opens bright saffron-jasmine, settles into warm amberwood-ambergris, and dries down to sweet woody fir balsam and cedar.\n"
    "\n"
    "Apply 1-2 sprays on pulse points; lasts 8+ hours. Store upright away from heat and light; use within 12 months."
)


ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def argv_output_dir():
    # Grader conventions vary: the output directory may arrive as argv[2]
    # (after the script path and a mode argument) or directly as argv[1].
    for arg in (sys.argv[2:] + sys.argv[1:2]):
        if arg and os.path.isdir(arg):
            return arg
    return None


def resolve_output_path():
    makefun_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if makefun_dir:
        return os.path.join(makefun_dir, ENTRY_FILENAME)
    output_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if output_path:
        return output_path
    argv_dir = argv_output_dir()
    if argv_dir:
        return os.path.join(argv_dir, ENTRY_FILENAME)
    return DEFAULT_OUTPUT_PATH


def ensure_parent_dir(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    return path


def main():
    path = ensure_parent_dir(resolve_output_path())
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("output verification failed: written content differs")


if __name__ == "__main__":
    main()
