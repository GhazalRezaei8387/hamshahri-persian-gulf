from src.analysis.common import load_documents
from src.analysis.preprocessing import tokenize, PERSIAN_STOPWORDS


def build_positional_index(documents):
    positional_index = {}

    for doc_id, text in documents.items():
        tokens = tokenize(text)

        for position, word in enumerate(tokens):

            if word in PERSIAN_STOPWORDS:
                continue

            if word not in positional_index:
                positional_index[word] = {}

            if doc_id not in positional_index[word]:
                positional_index[word][doc_id] = []

            positional_index[word][doc_id].append(position)

    return positional_index


def near_search(index, word1, word2, distance=5):
    results = []

    if word1 not in index or word2 not in index:
        return results

    common_docs = (
        set(index[word1].keys()) &
        set(index[word2].keys())
    )

    for doc_id in common_docs:
        positions1 = index[word1][doc_id]
        positions2 = index[word2][doc_id]

        for pos1 in positions1:
            for pos2 in positions2:
                if 0 < abs(pos1 - pos2) <= distance:
                    results.append(doc_id)
                    break
            else:
                continue
            break

    return sorted(results)


if __name__ == "__main__":
    documents = load_documents()
    index = build_positional_index(documents)

    print("=" * 50)
    print("EXERCISE 5: POSITIONAL INDEX AND NEAR SEARCH")
    print("=" * 50)

    print(f"Unique terms: {len(index)}")

    word1 = "خلیج"
    word2 = "فارس"

    results = near_search(index, word1, word2, distance=5)

    print(f"\nQuery: {word1} NEAR/5 {word2}")
    print(f"Retrieved documents: {len(results)}")
    print("Sample results:", results[:10])