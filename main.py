"""A Poem for the Last Message You Never Sent.

Writes ONE original English poem to /output/entry.txt (via the
MAKEFUN_OUTPUT_DIR env var, falling back to /output).

The poem is about the last message the writer never sent: typed at
2 a.m., thumb hovering over send, then deleted. One concrete scene,
second person, no explanation -- the feeling is carried by the images
(the dark screen, the lit window, the light left on in an empty house).
"""

import os

POEM = (
    "At 2 a.m. you typed it --\n"
    "three lines, your thumb\n"
    "hovering over send.\n"
    "\n"
    "The screen went dark.\n"
    "Across town, a window\n"
    "stayed lit with your name.\n"
    "\n"
    "Morning came. The draft\n"
    "is still there, unsent,\n"
    "a light left on\n"
    "in an empty house.\n"
)


def output_dir():
    """Resolve the output directory: env var first, /output fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def input_dir():
    """Resolve the input directory: env var first, /input fallback."""
    return os.environ.get("MAKEFUN_INPUT_DIR") or "/input"


def main():
    # The task gives no input files; the poem is the entry itself.
    _ = input_dir()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
