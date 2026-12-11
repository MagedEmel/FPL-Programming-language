import re
from enum import Enum, auto


class TokenType(Enum):
    # ----- Member 1: Keywords & Identifiers -----
    KEYWORD = auto()
    IDENTIFIER = auto()


# ======================================================================
# Member 1 section
# ======================================================================
KEYWORDS = frozenset({
    "say", "make", "ask",
    "if", "else", "repeat", "while",
    "function", "run", "with", "give",
    "add", "to", "end",
    "and", "or", "not",
    "random", "wait", "stop",
})

RESERVED_LITERALS = frozenset({"true", "false", "null"})
IDENTIFIER_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
COMMENT_MARKER = "**"


def is_identifier_shape(word):
    return isinstance(word, str) and IDENTIFIER_PATTERN.fullmatch(word) is not None


def is_keyword(word):
    return is_identifier_shape(word) and word.lower() in KEYWORDS


def is_literal_word(word):
    return is_identifier_shape(word) and word.lower() in RESERVED_LITERALS


def is_reserved_word(word):
    return is_keyword(word) or is_literal_word(word)


def is_valid_identifier(name):
    return is_identifier_shape(name) and not is_reserved_word(name)


def is_comment_delimiter(line):
    return isinstance(line, str) and line.strip() == COMMENT_MARKER


def classify_word(word):
    if not isinstance(word, str):
        raise TypeError(f"word must be a string, got {type(word).__name__}")
    if not is_identifier_shape(word):
        raise ValueError(f"not a valid Mivora word: {word!r}")
    lowered = word.lower()          # Say == say == SAY
    if lowered in RESERVED_LITERALS:
        raise ValueError(f"{lowered!r} is a value, not a keyword or a name")
    if lowered in KEYWORDS:
        return TokenType.KEYWORD, lowered
    return TokenType.IDENTIFIER, lowered