import re
from enum import Enum, auto


class TokenType(Enum):
    # ----- Member 1: Keywords & Identifiers -----
    KEYWORD = auto()
    IDENTIFIER = auto()
    # ----- Member 2: Data Tokens -----
    NUMBER = auto()
    STRING = auto()
    BOOLEAN = auto()
    NULL = auto()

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

# ======================================================================
# Member 2: Data Tokens
# ======================================================================
NUMBER_PATTERN = re.compile(r"\d+(?:\.\d+)?")
STRING_PATTERN = re.compile(r'"(?:[^"\\]|\\.)*"', re.DOTALL)

def decode_string(value):
    content = value[1:-1]
    escapes = {
        "n": "\n",
        "t": "\t",
        '"': '"',
        "\\": "\\"
    }
    result = ""
    i = 0
    while i < len(content):
        if content[i] == "\\":
            i += 1
            if i >= len(content):
                raise ValueError("Invalid escape sequence")
            char = content[i]
            if char not in escapes:
                raise ValueError(f"Invalid escape sequence: \\{char}")
            result += escapes[char]
        else:
            result += content[i]
        i += 1
    return result

def classify_data_token(value):
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    
    # Check NUMBER
    if NUMBER_PATTERN.fullmatch(value):
        if "." in value:
            return TokenType.NUMBER, float(value)
        return TokenType.NUMBER, int(value)
    
    # Check STRING
    if STRING_PATTERN.fullmatch(value):
        return TokenType.STRING, decode_string(value)

    # Check BOOLEAN
    lowered = value.lower()
    if lowered == "true":
        return TokenType.BOOLEAN, True
    if lowered == "false":
        return TokenType.BOOLEAN, False

    # Check NULL
    if lowered == "null":
        return TokenType.NULL, None

    raise ValueError(f"invalid data token: {value!r}")
