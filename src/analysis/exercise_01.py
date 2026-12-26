import pandas as pd

from src.analysis.common import load_documents
from src.analysis.preprocessing import preprocess


def create_incidence_matrix(documents):
    tokenized_documents = {
        doc_id: preprocess(text)
        for doc_id, text in documents.items()
    }

    terms = sorted({
        word
        for tokens in tokenized_documents.values()
        for word in tokens
    })

    matrix = pd.DataFrame(
        0,
        index=terms,
        columns=tokenized_documents.keys(),
        dtype="uint8"
    )

    for doc_id, tokens in tokenized_documents.items():
        for word in set(tokens):
            matrix.loc[word, doc_id] = 1

    return matrix


if __name__ == "__main__":
    documents = load_documents()
    matrix = create_incidence_matrix(documents)

    print("=" * 50)
    print("EXERCISE 1: TERM-DOCUMENT INCIDENCE MATRIX")
    print("=" * 50)

    print(f"Number of documents: {matrix.shape[1]}")
    print(f"Number of unique terms: {matrix.shape[0]}")
    print(f"Matrix shape: {matrix.shape}")

    print("\nSample of incidence matrix:")
    print(matrix.iloc[:15, :5])

    total_cells = matrix.size
    nonzero_cells = int(matrix.values.sum())

    print("\nMatrix statistics:")
    print(f"Total cells: {total_cells}")
    print(f"Non-zero cells: {nonzero_cells}")
    print(f"Density: {nonzero_cells / total_cells:.4%}")
