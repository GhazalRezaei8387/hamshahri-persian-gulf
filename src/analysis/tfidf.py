import math

from src.analysis.common import load_documents
from src.analysis.inverted_index import build_inverted_index


def calculate_idf(inverted_index, total_documents):
    idf = {}

    for word, postings in inverted_index.items():
        document_frequency = len(postings)
        idf[word] = math.log(total_documents / document_frequency)

    return idf


def calculate_tfidf(inverted_index, total_documents):
    idf = calculate_idf(inverted_index, total_documents)

    tfidf_scores = {}

    for word, postings in inverted_index.items():
        for doc_id, frequency in postings.items():

            tf = frequency
            score = tf * idf[word]

            if doc_id not in tfidf_scores:
                tfidf_scores[doc_id] = {}

            tfidf_scores[doc_id][word] = score

    return tfidf_scores


def calculate_document_lengths(tfidf_scores):
    document_lengths = {}

    for doc_id, document_vector in tfidf_scores.items():
        squared_sum = sum(
            weight ** 2
            for weight in document_vector.values()
        )

        document_lengths[doc_id] = math.sqrt(squared_sum)

    return document_lengths


if __name__ == "__main__":
    documents = load_documents()
    inverted_index = build_inverted_index(documents)

    idf = calculate_idf(inverted_index, len(documents))

    tfidf = calculate_tfidf(
        inverted_index,
        len(documents)
    )

    document_lengths = calculate_document_lengths(tfidf)

    print("=" * 50)
    print("TF-IDF CALCULATION")
    print("=" * 50)

    print(f"Total documents: {len(documents)}")
    print(f"Unique terms: {len(idf)}")
    print(f"Documents with TF-IDF scores: {len(tfidf)}")

    for doc_id in ["Doc1", "Doc2", "Doc3"]:
        print(f"\n{doc_id} - Vector length: {document_lengths[doc_id]:.4f}")

        top_terms = sorted(
            tfidf[doc_id].items(),
            key=lambda item: item[1],
            reverse=True
        )[:10]

        for word, score in top_terms:
            print(f"{word}: {score:.4f}")
