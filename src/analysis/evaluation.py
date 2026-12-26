def precision_at_k(retrieved, relevant, k):
    if k <= 0:
        raise ValueError("k must be greater than zero")

    top_k = retrieved[:k]

    if not top_k:
        return 0.0

    relevant_retrieved = sum(
        1 for doc_id in top_k
        if doc_id in relevant
    )

    return relevant_retrieved / k


def average_precision(retrieved, relevant):
    if not relevant:
        return 0.0

    relevant_count = 0
    precision_sum = 0.0

    for rank, doc_id in enumerate(retrieved, start=1):
        if doc_id in relevant:
            relevant_count += 1
            precision_sum += relevant_count / rank

    return precision_sum / len(relevant)


def mean_average_precision(results, relevance_judgments):
    if not results:
        return 0.0

    scores = []

    for query, retrieved in results.items():
        relevant = relevance_judgments.get(query, set())
        scores.append(average_precision(retrieved, relevant))

    return sum(scores) / len(scores)


if __name__ == "__main__":
    print("=" * 50)
    print("INFORMATION RETRIEVAL EVALUATION")
    print("=" * 50)

    print("Evaluation functions are ready.")
    print("Metrics: Precision@K, Average Precision, MAP")
    print(
        "\nNote: Valid evaluation requires "
        "real relevance judgments for each query."
    )
