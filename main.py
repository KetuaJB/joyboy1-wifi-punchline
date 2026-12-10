#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint (Akun 1 / @joyboy1).

Writes one Wi-Fi password one-liner to /output/entry.txt. The gate
requires UTF-8 text of 1 to 140 characters, not only white space;
the joke below is 122 characters, so it passes with room to spare.
"""

import os

JOKE = "The Wi-Fi password is on a sticky note under the router, next to the note that says never write passwords on sticky notes."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(JOKE) <= 140, "entry must be 1-140 characters"
    assert JOKE.strip(), "entry must not be only white space"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
