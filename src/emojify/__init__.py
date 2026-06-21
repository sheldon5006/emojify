"""emojify — replace :word: shortcodes with emoji. Fully offline, no API calls."""

from .core import emojify, known_shortcodes, EMOJI_MAP

__all__ = ["emojify", "known_shortcodes", "EMOJI_MAP"]
__version__ = "0.1.0"
