"""
Measure the spell checker on a public list of real misspellings.
Each line of spelling_test_data.txt is:  correct word: wrong1 wrong2 ...
"""

from spell_checker import SpellChecker

TEST_FILE = "spelling_test_data.txt"


def load_test_pairs(path):
    """Read (wrong word, correct word) pairs from the test file."""
    pairs = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if ":" in line:
                correct_word, wrong_words = line.lower().split(":", 1)
                pairs += [(wrong, correct_word.strip())
                          for wrong in wrong_words.split()]
    return pairs


def main():
    checker = SpellChecker()
    pairs = load_test_pairs(TEST_FILE)
    detected = first_correct = top_three_correct = 0

    for wrong_word, correct_word in pairs:
        if checker.is_correct(wrong_word):
            continue                        # the mistake was missed
        detected += 1
        suggestions = checker.suggest(wrong_word)
        first_correct += suggestions[:1] == [correct_word]
        top_three_correct += correct_word in suggestions

    total = len(pairs)
    print(f"Misspelled words tested     : {total}")
    for label, count in (("Detected as wrong", detected),
                         ("Correct first suggestion", first_correct),
                         ("Correct word in top three", top_three_correct)):
        print(f"{label:<28}: {count} ({count / total:.1%})")


if __name__ == "__main__":
    main()
