"""
emojify.core — replaces :word: shortcodes with emoji. Fully offline.
"""

from __future__ import annotations
import re

EMOJI_MAP: dict[str, str] = {
    "fire": "🔥", "smile": "😄", "heart": "❤️", "rocket": "🚀",
    "tada": "🎉", "wave": "👋", "star": "⭐", "bug": "🐛",
    "check": "✅", "brain": "🧠", "thumbsup": "👍", "thumbsdown": "👎",
    "eyes": "👀", "100": "💯", "clap": "👏", "thinking": "🤔",
    "skull": "💀", "joy": "😂", "cry": "😢", "warning": "⚠️",
    "lock": "🔒", "key": "🔑", "bulb": "💡", "package": "📦",
    "rainbow": "🌈", "sun": "☀️", "moon": "🌙", "coffee": "☕",
}

_PATTERN = re.compile(r":([a-zA-Z0-9_+-]+):")


def emojify(text: str, custom_map: dict[str, str] | None = None) -> str:
    """
    Replace :word: shortcodes in text with emoji.

    Args:
        text: the input text, e.g. "shipped it :rocket:"
        custom_map: optional extra/override mappings, merged on top of the
            built-in EMOJI_MAP.

    Returns:
        The text with known shortcodes replaced. Unknown :word: codes are
        left untouched.
    """
    mapping = EMOJI_MAP if custom_map is None else {**EMOJI_MAP, **custom_map}

    def replace(match: re.Match) -> str:
        word = match.group(1)
        return mapping.get(word.lower(), match.group(0))

    return _PATTERN.sub(replace, text)


def known_shortcodes() -> list[str]:
    """Return all built-in shortcode words (without the colons)."""
    return sorted(EMOJI_MAP.keys())
