"""
Spell Checker - Natural Language Processing Project

Finds misspelled English words and suggests corrections using a
dictionary-based approach: edit distance + word frequency.

Run:  python spell_checker.py            (type your own sentences)
      python spell_checker.py --demo     (show the sample sentences)
"""

import re
import sys
from collections import Counter

import nltk
from nltk.corpus import brown, wordnet, words
from nltk.stem import WordNetLemmatizer

ALPHABET = "abcdefghijklmnopqrstuvwxyz"

SAMPLE_SENTENCES = [
    "I recieved your mesage yesterday.",
    "The goverment will anounce the new polcy tomorow.",
    "She is learning langauge procesing at the univercity.",
    "This sentence is written correctly.",
]


# ---------- 1. DATASET ----------
def load_dataset():
    """Load word counts and build the dictionary from three NLTK sources."""
    for package in ("brown", "words", "wordnet"):
        nltk.download(package, quiet=True)

    # Brown Corpus: how often each word is used in real English text
    word_counts = Counter(
        word.lower() for word in brown.words() if word.isalpha()
    )
    # Dictionary = Brown words + NLTK word list + WordNet vocabulary
    dictionary = set(word_counts)
    dictionary.update(word.lower() for word in words.words())
    dictionary.update(word for word in wordnet.all_lemma_names()
                      if word.isalpha())
    return word_counts, dictionary


# ---------- 2. TEXT PREPROCESSING ----------
def tokenize(text):
    """Split text into words (keeping don't, it's), spaces and punctuation."""
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)*|[^A-Za-z]+", text)


# ---------- 3. PROCESSING LOGIC ----------
def one_edit_away(word):
    """Return every string that is one typing mistake away from the word."""
    splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
    deletes = [left + right[1:] for left, right in splits if right]
    swaps = [left + right[1] + right[0] + right[2:]
             for left, right in splits if len(right) > 1]
    replaces = [left + letter + right[1:]
                for left, right in splits if right for letter in ALPHABET]
    inserts = [left + letter + right
               for left, right in splits for letter in ALPHABET]
    return set(deletes + swaps + replaces + inserts)


class SpellChecker:
    def __init__(self):
        self.word_counts, self.dictionary = load_dataset()
        self.lemmatizer = WordNetLemmatizer()

    def is_correct(self, word):
        """A word is correct if it, or its base form, is in the dictionary."""
        word = word.lower()
        if "'" in word or len(word) == 1:   # skip contractions and letters
            return True
        if word in self.dictionary:
            return True
        # Lemmatization: "laptops" -> "laptop", "emailed" -> "email"
        return any(self.lemmatizer.lemmatize(word, tag) in self.dictionary
                   for tag in ("n", "v"))

    def suggest(self, word, limit=3):
        """Return the best corrections, most frequent word first."""
        word = word.lower()
        edits = one_edit_away(word)
        # Try words one edit away first; only then try two edits
        candidates = edits & self.dictionary
        if not candidates:
            candidates = {second for first in edits
                          for second in one_edit_away(first)
                          if second in self.dictionary}
        # Sort by frequency; alphabetical order breaks ties
        ranked = sorted(
            candidates,
            key=lambda item: (-self.word_counts[item], item))
        return ranked[:limit]

    def check_text(self, text):
        """Return the corrected text and a list of (wrong word, suggestions)."""
        corrected_tokens = []
        mistakes = []
        for token in tokenize(text):
            if token[0].isalpha() and not self.is_correct(token):
                suggestions = self.suggest(token)
                mistakes.append((token, suggestions))
                if suggestions:
                    best = suggestions[0]
                    # Keep the capital letter of the original word
                    token = best.capitalize() if token[0].isupper() else best
            corrected_tokens.append(token)
        return "".join(corrected_tokens), mistakes


# ---------- 4. OUTPUT GENERATION ----------
def show_result(checker, text):
    """Print the input, the mistakes with suggestions, and the output."""
    corrected_text, mistakes = checker.check_text(text)
    print("Input    :", text)
    if not mistakes:
        print("Mistakes : none")
    for wrong_word, suggestions in mistakes:
        print(f"Mistake  : {wrong_word} -> "
              f"{', '.join(suggestions) or 'no suggestion'}")
    print("Corrected:", corrected_text)
    print()


# ---------- 5. INPUT HANDLING ----------
def main():
    print("Loading dataset...")
    checker = SpellChecker()

    if "--demo" in sys.argv:
        for sentence in SAMPLE_SENTENCES:
            show_result(checker, sentence)
        return

    print("Spell Checker ready. Press Enter on an empty line to quit.")
    while True:
        text = input("\nEnter text: ").strip()
        if not text:
            break
        show_result(checker, text)


if __name__ == "__main__":
    main()
