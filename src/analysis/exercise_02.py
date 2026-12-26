from src.analysis.common import load_documents
from src.analysis.exercise_01 import create_incidence_matrix


def boolean_search(matrix, word1, word2=None, operation="AND"):
    if word1 not in matrix.index:
        raise ValueError(f"Word '{word1}' not found")

    if operation == "NOT":
        result = 1 - matrix.loc[word1]

    elif operation in ("AND", "OR"):
        if word2 not in matrix.index:
            raise ValueError(f"Word '{word2}' not found")

        term1 = matrix.loc[word1]
        term2 = matrix.loc[word2]

        if operation == "AND":
            result = term1 & term2
        else:
            result = term1 | term2

    else:
        raise ValueError("Invalid operation")

    return result[result == 1].index.tolist()


if __name__ == "__main__":
    documents = load_documents()
    matrix = create_incidence_matrix(documents)

    queries = [
        ("خلیج", "فارس", "AND"),
        ("ایران", "کشتی", "OR"),
        ("ایران", None, "NOT")
    ]

    for word1, word2, operation in queries:
        results = boolean_search(
            matrix, word1, word2, operation
        )

        print("=" * 50)
        print(f"Query: {word1} {operation} {word2 or ''}")
        print(f"Retrieved documents: {len(results)}")
        print("Sample results:", results[:10])
