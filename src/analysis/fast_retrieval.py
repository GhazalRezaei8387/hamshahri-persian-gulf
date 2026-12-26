
import heapq
from collections import Counter

from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess
from src.analysis.inverted_index import build_inverted_index
from src.analysis.tfidf import (
    calculate_idf,
    calculate_tfidf,
    calculate_document_lengths
)


def fast_cosine_score(
    query,
    inverted_index,
    idf,
    tfidf_scores,
    document_lengths,
    k=10
):
    scores = {
        doc_id: 0.0
        for doc_id in document_lengths
    }

    query_terms = Counter(preprocess(query))

    for term, frequency in query_terms.items():

        if term not in inverted_index:
            continue

        query_weight = frequency * idf[term]
        postings = inverted_index[term]

        for doc_id in postings:
            document_weight = tfidf_scores[doc_id][term]

            scores[doc_id] += (
                query_weight * document_weight
            )

    for doc_id in scores:

        if document_lengths[doc_id] > 0:
            scores[doc_id] /= document_lengths[doc_id]

    top_k = heapq.nlargest(
        k,
        scores.items(),
        key=lambda item: item[1]
    )

    return top_k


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

    results = fast_cosine_score(
        query,
        inverted_index,
        idf,
        tfidf_scores,
        document_lengths,
        k=10
    )

    print("=" * 50)
    print("FAST COSINE SCORE")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"Total documents: {len(documents)}")

    print("\nTop 10 results:")

    for doc_id, score in results:
        print(f"{doc_id}: {score:.4f}")
