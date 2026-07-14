from rapidfuzz import fuzz

WAKE_WORD = "jarvis"

THRESHOLD = 75


def detect_wake_word(text):
    text = text.lower()

    words = text.split()

    for word in words:
        score = fuzz.ratio(word, WAKE_WORD)

        print(f"{word} -> {score}%")

        if score >= THRESHOLD:
            return True

    return False