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


def thresholded_cosine_score(
    query,
    inverted_index,
    idf,
    tfidf_scores,
    document_lengths,
    tau=2.0,
    k=10
):
    # Filter query terms based on IDF threshold
    query_terms = Counter(preprocess(query))

    filtered_terms = {
        term: frequency
        for term, frequency in query_terms.items()
        if term in idf and idf[term] >= tau
    }

    # Build candidate document set
    candidates_A = set()

    for term in filtered_terms:
        candidates_A.update(inverted_index[term].keys())

    # Calculate scores only for candidate documents
    scores = {
        doc_id: 0.0
        for doc_id in candidates_A
    }

    for term, frequency in filtered_terms.items():
        query_weight = frequency * idf[term]
        postings = inverted_index[term]

        for doc_id in postings:
            document_weight = tfidf_scores[doc_id][term]

            scores[doc_id] += query_weight * document_weight

    # Normalize scores
    for doc_id in scores:
        if document_lengths[doc_id] > 0:
            scores[doc_id] /= document_lengths[doc_id]

    # Return Top-K using heap
    topk_results = heapq.nlargest(
        k,
        scores.items(),
        key=lambda item: item[1]
    )

    return {
        "filtered_terms": filtered_terms,
        "candidates_A": candidates_A,
        "topk_results": topk_results
    }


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

    document_lengths = calculate_document_lengths(tfidf_scores)

    query = "کشتی های خلیج فارس"
    tau = 1.0
    k = 10

    output = thresholded_cosine_score(
        query,
        inverted_index,
        idf,
        tfidf_scores,
        document_lengths,
        tau=tau,
        k=k
    )

    print("=" * 50)
    print("THRESHOLDED COSINE RETRIEVAL")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"IDF threshold (tau): {tau}")

    print("\nFiltered terms:")
    print(output["filtered_terms"])

    print("\nNumber of candidate documents:")
    print(len(output["candidates_A"]))

    print("\nTop-K results:")
    for doc_id, score in output["topk_results"]:
        print(f"{doc_id}: {score:.4f}")
