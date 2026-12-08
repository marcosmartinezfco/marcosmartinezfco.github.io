"""Compare a script line with what a speech recogniser heard in its voice clip (`voice-track` spec).

Scripts spell numbers as they are said ("three and a half"); a recogniser often writes digits
("3.5"). Every number, however written, becomes one `#` token, so the check catches garbled,
skipped or extra words without tripping on number formatting. Not handled, as no script needs them
yet: "hundred and" ("one hundred and twenty"), compound thousands and pence below ten ("£4.05").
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
PARTS = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 8: "eighth", 10: "tenth", 12: "twelfth"}
DIGITS = re.compile(r"£?(?:\d[\d,]*)?\.?\d+(?:/\d+)?")
TEN = 10
TENS_VALUES = {20.0 + 10 * i for i in range(8)}
SCALE = {"hundred": 100, "thousand": 1000}
ADD = {"_half": 0.5, "_quarter": 0.25}
HALF = re.compile(r"\band an? (half|quarter)\b")  # "three and a half" is one number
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


def _digits(match: re.Match[str]) -> str:
    """Digits as plain values: "£4.25" -> "4 pounds 25", "21/6" -> "21 sixths", "10,000" -> "10000"."""
    token = match.group().replace(",", "")
    token = "0" + token if token.startswith(".") else token
    if token.startswith("£"):
        whole, _, pence = token[1:].partition(".")
        return f" {whole} pounds {pence} " if pence else f" {whole} pounds "
    if "/" in token:
        top, bottom = token.split("/")
        part = PARTS.get(int(bottom), f"over {bottom}")
        return f" {top} {part}{'s' if int(top) > 1 and int(bottom) in PARTS else ''} "
    return f" {token} "


def _number(token: str) -> float | None:
    return float(token) if re.fullmatch(r"\d+(?:\.\d+)?", token) else None


def _plain(value: float) -> str:
    return f"{value:g}"


def _merge(value: float, word: str) -> str | None:
    """The number `value` extended by the next word, or None when the word starts something new."""
    digit = UNITS.index(word) if word in UNITS else 0
    if value in TENS_VALUES and 0 < digit < TEN:
        return _plain(value + digit)  # "twenty" "one"
    if word in SCALE:
        return _plain(value * SCALE[word])  # "ten" "thousand"
    if word in ADD:
        return _plain(value + ADD[word])  # "three" "and a half"
    return _plain(value) + "." if word == "point" else None


def _word(word: str) -> str:
    if word in UNITS:
        return str(UNITS.index(word))
    return str(20 + 10 * TENS.index(word)) if word in TENS else word


def _values(words: list[str]) -> list[str]:
    """Spelled-out numbers become values: "twenty one" -> "21", "four point six seven" -> "4.67"."""
    out: list[str] = []
    decimal = False
    for word in words:
        if decimal and word in UNITS[:TEN]:
            out[-1] += str(UNITS.index(word))  # digits after "point"
            continue
        value = _number(out[-1]) if out else None
        if value is None and word == "point":  # "point four two" is 0.42
            out.append("0.")
            decimal = True
            continue
        merged = None if value is None else _merge(value, word)
        decimal = word == "point" and merged is not None
        if merged is None:
            out.append(_word(word))
        else:
            out[-1] = merged
    return [w.removesuffix(".") for w in out]


def spoken_words(text: str) -> list[str]:
    """Lowercase words without punctuation or hyphens; numbers as values, however they were written."""
    text = DIGITS.sub(_digits, text.lower().replace("-", " ").replace("'", ""))
    text = HALF.sub(lambda m: f" _{m.group(1)} ", text)
    text = re.sub(r"[^a-z0-9._ ]|(?<!\d)\.|\.(?!\d)", " ", text)
    return _join_letters(_values([SOUND_ALIKE.get(w, w) for w in text.split()]))


def word_errors(expected: str, heard: str) -> int:
    """Word-level edit distance: substitutions, insertions and deletions."""
    a, b = expected.split(), heard.split()
    row = list(range(len(b) + 1))
    for i, word in enumerate(a, start=1):
        prev, row[0] = row[0], i
        for j, other in enumerate(b, start=1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (word != other))
    return row[-1]


def _numbers(words: list[str]) -> list[str]:
    return sorted(w for w in words if _number(w) is not None)


def misheard(line: str, heard: str) -> bool:
    """True when a number differs, or the words differ by more than a recogniser slip."""
    expected, got = spoken_words(line), spoken_words(heard)
    errors = word_errors(" ".join(expected), " ".join(got))
    return _numbers(expected) != _numbers(got) or errors > 1 + int(len(expected) * ERRORS_PER_WORD)
