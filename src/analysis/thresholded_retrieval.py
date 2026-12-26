from src.analysis.common import load_documents
from src.analysis.inverted_index import build_inverted_index
from src.analysis.tfidf import calculate_tfidf
from src.analysis.fast_retrieval import fast_search


def threshold_search(query, documents, inverted_index, tfidf_scores, threshold=0.10):
    results = fast_search(
        query,
        documents,
        inverted_index,
        tfidf_scores
    )

    return [
        (doc_id, score)
        for doc_id, score in results
        if score >= threshold
    ]


if __name__ == "__main__":
    documents = load_documents()
    inverted_index = build_inverted_index(documents)

    tfidf_scores = calculate_tfidf(
        inverted_index,
        len(documents)
    )

    query = "کشتی های خلیج فارس"
    threshold = 0.10

    results = threshold_search(
        query,
        documents,
        inverted_index,
        tfidf_scores,
        threshold
    )

    print("=" * 50)
    print("THRESHOLDED RETRIEVAL")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"Similarity threshold: {threshold}")
    print(f"Retrieved documents: {len(results)}")

    print("\nResults:")

    for doc_id, score in results[:10]:
        print(f"{doc_id}: {score:.4f}")
