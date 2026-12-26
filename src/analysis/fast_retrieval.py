from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess
from src.analysis.inverted_index import build_inverted_index
from src.analysis.tfidf import calculate_tfidf
from src.analysis.cosine_similarity import cosine_similarity


def fast_search(query, documents, inverted_index, tfidf_scores):
    query_tokens = preprocess(query)

    candidate_docs = set()

    for word in query_tokens:
        if word in inverted_index:
            candidate_docs.update(inverted_index[word].keys())

    query_frequency = {}

    for word in query_tokens:
        query_frequency[word] = query_frequency.get(word, 0) + 1

    import math

    query_vector = {}

    for word, frequency in query_frequency.items():
        if word in inverted_index:
            tf = 1 + math.log(frequency)
            idf = math.log(
                len(documents) / len(inverted_index[word])
            )
            query_vector[word] = tf * idf

    results = []

    for doc_id in candidate_docs:
        score = cosine_similarity(
            query_vector,
            tfidf_scores[doc_id]
        )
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

    results = fast_search(
        query,
        documents,
        inverted_index,
        tfidf_scores
    )

    print("=" * 50)
    print("FAST RETRIEVAL")
    print("=" * 50)

    print(f"Query: {query}")
    print(f"Total documents: {len(documents)}")
    print(f"Candidate documents: {len(results)}")

    print("\nTop 10 results:")

    for doc_id, score in results[:10]:
        print(f"{doc_id}: {score:.4f}")
