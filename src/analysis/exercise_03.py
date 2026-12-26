from src.analysis.common import load_documents
from src.analysis.preprocessing import tokenize, remove_stopwords


if __name__ == "__main__":
    documents = load_documents()

    print("=" * 50)
    print("EXERCISE 3: TOKENIZATION AND STOPWORD REMOVAL")
    print("=" * 50)

    print(f"Total documents: {len(documents)}")

    for doc_id, text in list(documents.items())[:1]:
        tokens = tokenize(text)
        filtered_tokens = remove_stopwords(tokens)

        print(f"\nDocument: {doc_id}")
        print(f"Tokens before removal: {len(tokens)}")
        print(f"Tokens after removal: {len(filtered_tokens)}")

        print("\nOriginal tokens:")
        print(tokens[:40])

        print("\nFiltered tokens:")
        print(filtered_tokens[:40])
