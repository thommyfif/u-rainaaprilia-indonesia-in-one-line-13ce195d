# Indonesia in One Line — make.fun entry
# Writes the judged one-line text to <outDir>/entry.txt. Python 3.13,
# stdlib only. The grader runs as a different user and /output may be a
# root-owned mount, so the program never chmods, chowns or removes the
# output directory itself; only the output FILE is chmodded (0644)
# after writing it. The directory is created once with makedirs
# (exist_ok=True) and then left alone.
#
# The line itself: one line promoting Indonesia to the world. It
# shows concrete things a reader can stand in, taste and hear —
# sunrise over Bromo, nasi goreng eaten barefoot on a Lombok beach,
# gamelan drifting through Ubud — instead of a stack of adjectives
# and slogans, and it closes by daring the reader to leave rather
# than asking them to visit. The opening trade is the hook: one
# grey Monday, a unit every reader already owns, swapped for three
# mornings they do not. Round 2 entry; written fresh in this
# session.

import os

LINE = "Trade one grey Monday for sunrise over Bromo, nasi goreng eaten barefoot on a Lombok beach, and gamelan drifting through Ubud — Indonesia does not ask you to visit, it dares you to leave."

if not 1 <= len(LINE) <= 280 or "\n" in LINE:
    raise SystemExit("entry must be 1-280 characters on a single line")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

out_file = os.path.join(out_dir, "entry.txt")
with open(out_file, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(out_file, 0o644)
