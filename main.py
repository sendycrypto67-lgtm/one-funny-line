#!/usr/bin/env python3
"""One Funny Line.

Writes one short funny line to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

LINE = "I bought noise-cancelling headphones to block out my neighbours. Now I can hear my own thoughts \u2014 and they're worse."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert text.endswith("."), "the line must land on a final stop"
    assert "headphones" in text.lower(), "the setup must name the headphones"
    assert "thoughts" in text.lower(), "the payoff must name the thoughts"
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()
