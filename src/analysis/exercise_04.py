from src.analysis.preprocessing import tokenize


SUFFIXES = [
    "ترین", "تر",
    "هایی", "های",
    "هایی", "ها",
    "شان", "مان",
    "ات", "ان"
]


def stem_persian(word):
    for suffix in SUFFIXES:
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            return word[:-len(suffix)]

    return word


def simple_lemmatize(word):
    irregular_words = {
        "است": "بودن",
        "هست": "بودن",
        "بود": "بودن",
        "هستند": "بودن",
        "شد": "شدن",
        "شده": "شدن",
        "شدند": "شدن",
        "کرد": "کردن",
        "کرده": "کردن",
        "کردند": "کردن"
    }

    return irregular_words.get(word, stem_persian(word))


if __name__ == "__main__":
    words = [
        "کشتی",
        "کشتیها",
        "کشتیهای",
        "خبرها",
        "بزرگترین",
        "بزرگتر",
        "شده",
        "کردند"
    ]

    print("EXERCISE 4: PERSIAN STEMMING AND LEMMATIZATION")

    for word in words:
        print(
            f"{word:15} | "
            f"Stem: {stem_persian(word):12} | "
            f"Lemma: {simple_lemmatize(word)}"
        )
