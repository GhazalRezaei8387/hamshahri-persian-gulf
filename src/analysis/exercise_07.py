from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess
from src.analysis.exercise_06 import edit_distance


def build_vocabulary(documents):
    vocabulary = set()

    for text in documents.values():
        vocabulary.update(preprocess(text))

    return vocabulary


def spelling_correction(word, vocabulary, max_distance=2):
    suggestions = []

    for candidate in vocabulary:
        distance = edit_distance(word, candidate)

        if distance <= max_distance:
            suggestions.append((candidate, distance))

    return sorted(suggestions, key=lambda item: (item[1], item[0]))


if __name__ == "__main__":
    documents = load_documents()
    vocabulary = build_vocabulary(documents)

    print("=" * 50)
    print("EXERCISE 7: SPELLING CORRECTION")
    print("=" * 50)

    test_words = ["کشتیی", "ایرانن", "خلیج", "دریایی"]

    print(f"Vocabulary size: {len(vocabulary)}")

    for word in test_words:
        suggestions = spelling_correction(word, vocabulary)
        print(f"\nInput word: {word}")
        print("Suggestions:", suggestions[:5])

    # English example from the original exercise
    english_vocabulary = {"grant", "grunt", "grand"}

    word = "grnt"
    suggestions = spelling_correction(
        word,
        english_vocabulary,
        max_distance=2
    )

    print("\nEnglish spelling correction")
    print(f"Input word: {word}")
    print("Suggestions:", suggestions)