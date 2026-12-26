from collections import defaultdict

from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess


def build_inverted_index(documents):
    inverted_index = defaultdict(dict)

    for doc_id, text in documents.items():
        tokens = preprocess(text)

        term_frequency = {}

        for word in tokens:
            term_frequency[word] = term_frequency.get(word, 0) + 1

        for word, frequency in term_frequency.items():
            inverted_index[word][doc_id] = frequency

    return dict(inverted_index)


if __name__ == "__main__":
    documents = load_documents()
    index = build_inverted_index(documents)

    print("=" * 50)
    print("INVERTED INDEX")
    print("=" * 50)

    print(f"Total documents: {len(documents)}")
    print(f"Unique terms: {len(index)}")

    for word in ["خلیج", "فارس", "ایران", "کشتی"]:
        print(f"\nTerm: {word}")
        print(f"Document frequency: {len(index.get(word, {}))}")
        print("Sample postings:")

        for doc_id, frequency in list(index.get(word, {}).items())[:5]:
            print(f"  {doc_id}: {frequency}")
