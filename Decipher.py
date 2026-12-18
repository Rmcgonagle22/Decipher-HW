
# COMP 340 - Decipher HW
# Student: [Ryan McGonagle]

# Check longer digit words before shorter ones.
BABY_DIGITS = [
    ("baaaaaaaaa", "9"),
    ("baaaaaaaa", "8"),
    ("baaaaaaa", "7"),
    ("baaaaaa", "6"),
    ("baaaaa", "5"),
    ("baaaa", "4"),
    ("baaa", "3"),
    ("baa", "2"),
    ("ba", "1"),
    ("b", "0")
]

BABY_SYMBOLS = [
    ("pee", "+"),
    ("gah", "-"),
    ("milk", "*"),
    ("heh", "/"),
    ("mama", "("),
    ("dada", ")")
]


def decipher(babyExp):
    srcCode = ""
    i = 0

    while i < len(babyExp):

        # Skip spaces
        if babyExp[i].isspace():
            i += 1
            continue

        # Check arithmetic symbols and parentheses
        matched = False

        for word, symbol in BABY_SYMBOLS:
            if babyExp.startswith(word, i):
                srcCode += symbol
                i += len(word)
                matched = True
                break

        if matched:
            continue

        # Check digit words, longest first
        digitMatch = None

        for word, digit in BABY_DIGITS:
            if babyExp.startswith(word, i):
                digitMatch = (word, digit)
                break

        if digitMatch is None:
            raise ValueError(
                "Unknown baby word near: " + babyExp[i:]
            )

        # Consecutive digit words form one number
        while digitMatch is not None:
            word, digit = digitMatch

            srcCode += digit
            i += len(word)

            # Allow spaces between digits
            while i < len(babyExp) and babyExp[i].isspace():
                i += 1

            digitMatch = None

            for nextWord, nextDigit in BABY_DIGITS:
                if babyExp.startswith(nextWord, i):
                    digitMatch = (nextWord, nextDigit)
                    break

    return srcCode
