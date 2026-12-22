"""Reeled In by Lunch — entry program.

The picture: a cheerful corgi in a tiny astronaut spacesuit floats in
zero gravity beside a round porthole window overlooking Earth. Its red
instant ramen cup is stuck fast to a glowing magnetic dock on the cabin
wall, so the cup cannot drift. One single golden noodle stretches in a
perfectly straight, taut line from the cup to the corgi's puckered
mouth, and the noodle is reeling the corgi in nose-first like a fish
on a line — ears streaming backward, stubby legs paddling, broth
droplets trailing behind, eyes squeezed shut in pure delight. One paw
grips the chopsticks that pinch the taut noodle; green onion rings and
a narutomaki slice float beside the cup.

The gag inverts the usual zero-gravity ramen problem: the noodles are
not escaping the dog, the lunch is catching the dog, and the dog could
not be happier about it.

This program only copies the finished entry.png sitting beside it into
the output directory. It uses the standard library only (os + shutil),
anchors the source to this file's own directory so the working
directory does not matter, honours MAKEFUN_OUTPUT_DIR with /output as
the default, never writes into the repository, and exits 0.

The copy is staged through a temporary file inside the output
directory and then moved into place with os.replace, so a reader can
never observe a half-written entry.png, and re-running the program
simply replaces the previous output with identical bytes.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # Treat an unset, empty, or whitespace-only variable as "use the
    # default", and normalise a relative or ~-prefixed path so the
    # destination does not depend on how the grader spells it.
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = os.path.abspath(os.path.expanduser(configured or "/output"))
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    staging = os.path.join(out_dir, ".entry.png.tmp")
    shutil.copyfile(source, staging)
    os.replace(staging, destination)


if __name__ == "__main__":
    main()
