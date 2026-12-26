import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "hamshahri_persian_gulf.json"
)


def load_documents():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        articles = json.load(file)

    documents = {}

    for index, article in enumerate(articles, start=1):
        title = article.get("title") or ""
        content = article.get("content") or ""

        text = f"{title}\n{content}".strip()

        if text:
            documents[f"Doc{index}"] = text

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print("=" * 50)
    print("NEWS DATASET")
    print("=" * 50)
    print(f"Total documents: {len(documents)}")

    if documents:
        first_doc = next(iter(documents))
        print(f"\nSample document: {first_doc}")
        print(documents[first_doc][:1000])
        