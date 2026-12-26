import math

from src.analysis.common import load_documents
from src.analysis.inverted_index import build_inverted_index


def calculate_tfidf(inverted_index, total_documents):
    tfidf_scores = {}

    for word, postings in inverted_index.items():
        document_frequency = len(postings)

        idf = math.log(total_documents / document_frequency)

        for doc_id, frequency in postings.items():
            tf = 1 + math.log(frequency)

            score = tf * idf

            if doc_id not in tfidf_scores:
                tfidf_scores[doc_id] = {}

            tfidf_scores[doc_id][word] = score

    return tfidf_scores


if __name__ == "__main__":
    documents = load_documents()
    inverted_index = build_inverted_index(documents)

    tfidf = calculate_tfidf(
        inverted_index,
        len(documents)
    )

    print("=" * 50)
    print("TF-IDF CALCULATION")
    print("=" * 50)

    print(f"Total documents: {len(documents)}")
    print(f"Documents with TF-IDF scores: {len(tfidf)}")

    for doc_id in ["Doc1", "Doc2", "Doc3"]:
        print(f"\n{doc_id} - Top 10 terms:")

        top_terms = sorted(
            tfidf[doc_id].items(),
            key=lambda item: item[1],
            reverse=True
        )[:10]

        for word, score in top_terms:
            print(f"{word}: {score:.4f}")
