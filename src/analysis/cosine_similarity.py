import math

from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess
from src.analysis.inverted_index import build_inverted_index
from src.analysis.tfidf import calculate_tfidf


def cosine_similarity(vector1, vector2):
    common_terms = set(vector1) & set(vector2)

    dot_product = sum(
        vector1[word] * vector2[word]
        for word in common_terms
    )

    norm1 = math.sqrt(sum(value ** 2 for value in vector1.values()))
    norm2 = math.sqrt(sum(value ** 2 for value in vector2.values()))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)


def search(query, documents, tfidf_scores, inverted_index):
    query_tokens = preprocess(query)

    query_frequency = {}

    for word in query_tokens:
        query_frequency[word] = query_frequency.get(word, 0) + 1

    total_documents = len(documents)
    query_vector = {}

    for word, frequency in query_frequency.items():
        if word in inverted_index:
            tf = 1 + math.log(frequency)
            idf = math.log(total_documents / len(inverted_index[word]))
            query_vector[word] = tf * idf

    results = []

    for doc_id, document_vector in tfidf_scores.items():
        score = cosine_similarity(query_vector, document_vector)

        if score > 0:
            results.append((doc_id, score))

    return sorted(results, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    documents = load_documents()
    inverted_index = build_inverted_index(documents)

    tfidf_scores = calculate_tfidf(
        inverted_index,
        len(documents)
    )

    query = "کشتی های خلیج فارس"

    results = search(
        query,
        documents,
        tfidf_scores,
        inverted_index
    )

    print("=" * 50)
    print("COSINE SIMILARITY RETRIEVAL")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"Retrieved documents: {len(results)}")

    print("\nTop 10 results:")

    for doc_id, score in results[:10]:
        print(f"{doc_id}: {score:.4f}")
