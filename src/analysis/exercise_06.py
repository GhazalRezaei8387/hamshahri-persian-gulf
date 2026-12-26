def edit_distance(word1, word2):
    m = len(word1)
    n = len(word2)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):

            cost = 0 if word1[i - 1] == word2[j - 1] else 1

            deletion = dp[i - 1][j] + 1
            insertion = dp[i][j - 1] + 1
            substitution = dp[i - 1][j - 1] + cost

            dp[i][j] = min(
                deletion,
                insertion,
                substitution
            )

    return dp[m][n]


if __name__ == "__main__":
    test_words = [
        ("کشتی", "کشتی"),
        ("کشتی", "کشور"),
        ("ایران", "ایرانی"),
        ("دریا", "دریایی"),
        ("خلیج", "فارس")
    ]

    print("=" * 50)
    print("EXERCISE 6: EDIT DISTANCE")
    print("=" * 50)

    for word1, word2 in test_words:
        distance = edit_distance(word1, word2)

        print(f"{word1} -> {word2} : {distance}")
