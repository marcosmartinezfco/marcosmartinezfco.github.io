"""Compare a script line with what a speech recogniser heard in its voice clip (`voice-track` spec).

Scripts spell numbers as they are said ("three and a half"); a recogniser often writes digits
("3.5"). Every number, however written, becomes one `#` token, so the check catches garbled,
skipped or extra words without tripping on number formatting.
"""

import re

UNITS = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
]
TENS = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
PARTS = ["half", "halves", "third", "quarter", "fifth", "sixth", "eighth", "tenth", "twelfth"]
SCALES = ["hundred", "thousand", "point", "pound", "pounds"]
NUMBER_WORDS = {*UNITS, *TENS, *SCALES, *PARTS, *(f"{p}s" for p in PARTS)}
DIGITS = re.compile(r"£?\d[\d,]*(?:\.\d+)?(?:/\d+)?")
FRACTION = re.compile(r"\band an? (half|quarter)\b")  # "three and a half" reads as one number
SOUND_ALIKE = {"role": "roll", "roles": "rolls", "dye": "die"}  # a recogniser cannot tell these apart
ERRORS_PER_WORD = 1 / 20  # one recogniser slip per line, plus one per 20 words


def _join_letters(words: list[str]) -> list[str]:
    """Spelled-out letters ("v k") become one word ("vk"), the way a recogniser writes them."""
    out: list[str] = []
    letters = False
    for word in words:
        single = len(word) == 1 and word.isalpha() and word not in ("a", "i")
        if single and letters:
            out[-1] += word
        else:
            out.append(word)
        letters = single
    return out


def spoken_words(text: str) -> list[str]:
    """Lowercase words without punctuation or hyphens; each number is one `#` token."""
    text = DIGITS.sub(" # ", text.lower().replace("-", " ").replace("'", ""))
    words = re.sub(r"[^a-z# ]+", " ", FRACTION.sub(r"\1", text)).split()
    tokens = ["#" if w in NUMBER_WORDS else SOUND_ALIKE.get(w, w) for w in words]
    collapsed = [t for i, t in enumerate(tokens) if t != "#" or i == 0 or tokens[i - 1] != "#"]
    return _join_letters(collapsed)


def word_errors(expected: str, heard: str) -> int:
    """Word-level edit distance: substitutions, insertions and deletions."""
    a, b = expected.split(), heard.split()
    row = list(range(len(b) + 1))
    for i, word in enumerate(a, start=1):
        prev, row[0] = row[0], i
        for j, other in enumerate(b, start=1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (word != other))
    return row[-1]


def misheard(line: str, heard: str) -> bool:
    """True when the clip's words differ from the line by more than a recogniser slip."""
    expected = spoken_words(line)
    errors = word_errors(" ".join(expected), " ".join(spoken_words(heard)))
    return errors > 1 + int(len(expected) * ERRORS_PER_WORD)
