import math
from collections import Counter

from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess
from src.analysis.inverted_index import build_inverted_index
from src.analysis.tfidf import (
    calculate_idf,
    calculate_tfidf,
    calculate_document_lengths
)


def cosine_similarity(
    query,
    inverted_index,
    idf,
    tfidf_scores,
    document_lengths
):
    query_terms = Counter(preprocess(query))

    scores = {}

    for doc_id, document_vector in tfidf_scores.items():
        score = 0.0

        for term, frequency in query_terms.items():
            if term in document_vector and term in idf:
                query_weight = frequency * idf[term]
                document_weight = document_vector[term]

                score += query_weight * document_weight

        if document_lengths[doc_id] > 0:
            score /= document_lengths[doc_id]

        if score > 0:
            scores[doc_id] = score

    return sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )


if __name__ == "__main__":
    documents = load_documents()

    inverted_index = build_inverted_index(documents)

    total_documents = len(documents)

    idf = calculate_idf(
        inverted_index,
        total_documents
    )

    tfidf_scores = calculate_tfidf(
        inverted_index,
        total_documents
    )

    document_lengths = calculate_document_lengths(
        tfidf_scores
    )

    query = "کشتی های خلیج فارس"

    results = cosine_similarity(
        query,
        inverted_index,
        idf,
        tfidf_scores,
        document_lengths
    )

    print("=" * 50)
    print("COSINE SIMILARITY RETRIEVAL")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"Retrieved documents: {len(results)}")

    print("\nTop 10 results:")

    for doc_id, score in results[:10]:
        print(f"{doc_id}: {score:.4f}")