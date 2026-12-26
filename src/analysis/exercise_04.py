from nltk.stem import PorterStemmer, WordNetLemmatizer


# Persian stemming and lemmatization

SUFFIXES = [
    "ترین", "تر",
    "هایی", "های",
    "ها",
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


# English stemming and lemmatization

porter = PorterStemmer()
lemmatizer = WordNetLemmatizer()


def stem_english(word):
    return porter.stem(word)


def lemmatize_english(word, pos="v"):
    return lemmatizer.lemmatize(word, pos=pos)


if __name__ == "__main__":

    print("=" * 60)
    print("EXERCISE 4: STEMMING AND LEMMATIZATION")
    print("=" * 60)

    print("\nPERSIAN WORDS")

    persian_words = [
        "کشتی",
        "کشتیها",
        "کشتیهای",
        "خبرها",
        "بزرگترین",
        "بزرگتر",
        "شده",
        "کردند"
    ]

    for word in persian_words:
        print(
            f"{word:15} | "
            f"Stem: {stem_persian(word):12} | "
            f"Lemma: {simple_lemmatize(word)}"
        )

    print("\nENGLISH WORDS")

    english_words = [
        ("playing", "v"),
        ("played", "v"),
        ("studies", "n"),
        ("cars", "n"),
        ("running", "v")
    ]

    for word, pos in english_words:
        print(
            f"{word:15} | "
            f"Stem: {stem_english(word):12} | "
            f"Lemma: {lemmatize_english(word, pos)}"
        )