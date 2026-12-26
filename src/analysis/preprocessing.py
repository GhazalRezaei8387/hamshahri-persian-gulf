import re
from src.analysis.common import load_documents


PERSIAN_STOPWORDS = {
    "از", "به", "با", "در", "و", "یا", "که", "را",
    "این", "آن", "برای", "تا", "اما", "اگر", "بر",
    "یک", "هم", "نیز", "است", "هست", "بود", "شد",
    "شود", "شده", "کرد", "کرده", "می", "های", "ها",
    "وی", "او", "آنها", "ما", "من", "تو", "پس",
    "بر اساس", "درباره", "ضمن", "همچنین"
}


def normalize_text(text):
    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")
    text = text.replace("ـ", "")
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)
    text = text.replace("\u200c", " ")
    return text.lower()


def tokenize(text):
    text = normalize_text(text)
    return re.findall(r"[a-zA-Z]+|[آ-یءئؤإأٱك]+|[0-9۰-۹]+", text)


def remove_stopwords(tokens):
    return [word for word in tokens if word not in PERSIAN_STOPWORDS]


def preprocess(text):
    tokens = tokenize(text)
    return remove_stopwords(tokens)


if __name__ == "__main__":
    documents = load_documents()

    first_doc = next(iter(documents.values()))

    tokens = tokenize(first_doc)
    filtered_tokens = remove_stopwords(tokens)

    print("=" * 50)
    print("EXERCISE 3: TOKENIZATION AND STOPWORD REMOVAL")
    print("=" * 50)

    print(f"Total documents: {len(documents)}")
    print(f"Tokens before stopword removal: {len(tokens)}")
    print(f"Tokens after stopword removal: {len(filtered_tokens)}")

    print("\nOriginal tokens:")
    print(tokens[:40])

    print("\nTokens after stopword removal:")
    print(filtered_tokens[:40])
