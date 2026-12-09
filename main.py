"""Wi-Fi Password Punchline Sprint.

A deterministic, standard-library-only program that writes a single
original one-line joke about Wi-Fi passwords to /output/entry.txt.

The joke is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. The punchline turns on the
password itself: a token-effort "upgrade" from "password" to
"password1" that the hackers appreciate enough to acknowledge.
"""

import os

# The joke: setup (a minimal-effort password change) snaps to an
# unexpected thank-you from the hackers. Invented here; 1-140
# characters per the gate.
JOKE = (
    "I finally changed the Wi-Fi password from 'password' to "
    "'password1' \u2014 the hackers sent a thank-you card and a "
    "fruit basket."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = JOKE
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars"
    assert text.strip(), "joke must not be only whitespace"
    assert "\n" not in text, "joke must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
