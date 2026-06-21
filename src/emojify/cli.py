"""
emojify.cli — lets you run `emojify "shipped it :rocket:"` directly in your terminal.
"""

import argparse
import sys

from .core import emojify, known_shortcodes


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="emojify",
        description="Replace :word: shortcodes with emoji.",
    )
    parser.add_argument(
        "text",
        help="Text containing :word: shortcodes (or pipe it in via stdin)",
        nargs="?",
        default=None,
    )
    parser.add_argument(
        "--list", "-l", action="store_true",
        help="List all known shortcodes and exit",
    )

    args = parser.parse_args()

    if args.list:
        for word in known_shortcodes():
            print(f":{word}:")
        return

    raw = args.text if args.text is not None else sys.stdin.read()

    if not raw.strip():
        print("Error: no text provided. Try: emojify \"good job :tada:\"", file=sys.stderr)
        sys.exit(1)

    print(emojify(raw))


if __name__ == "__main__":
    main()
