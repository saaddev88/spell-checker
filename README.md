# Spell Checker

A simple NLP project in Python that finds misspelled English words and suggests corrections.

## How it works

1. Split the text into words.
2. Look up each word, and its lemma, in a dictionary built from NLTK data (Brown Corpus, word list, WordNet).
3. For a wrong word, find real words one edit away, or two edits if none are found.
4. Choose the word that is most frequent in the Brown Corpus.

## Run

```
pip install -r requirements.txt
python spell_checker.py          # type your own sentences
python spell_checker.py --demo   # sample sentences
python evaluate.py               # accuracy test
```

The NLTK data downloads automatically on the first run.

## Results

Tested on 270 real misspellings:

| Measure | Result |
|---|---|
| Detected as wrong | 92.6% |
| Correct word in top three suggestions | 80.7% |
| Correct first suggestion | 71.1% |

## Credits

The correction method and the test data (`spelling_test_data.txt`) come from Peter Norvig, [How to Write a Spelling Corrector](https://norvig.com/spell-correct.html).
