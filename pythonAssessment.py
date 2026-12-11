
ARTICLE_FILE = "article.txt"
PUNCTUATION = ".,!?;:\"'()[]-“”‘’"


def clean_word(word):
    return word.strip(PUNCTUATION).lower()


def count_specific_word(text, search_word):
    count = 0
    search_word = search_word.lower()
    for word in text.split():
        if clean_word(word) == search_word:
            count += 1
    return count


def identify_most_common_word(text):
    word_counts = {}
    for word in text.split():
        word = clean_word(word)
        if word != "":
            if word in word_counts:
                word_counts[word] += 1
            else:
                word_counts[word] = 1

    if len(word_counts) == 0:
        return None

    most_common = None
    highest_count = 0
    for word in word_counts:
        if word_counts[word] > highest_count:
            highest_count = word_counts[word]
            most_common = word
    return most_common


def calculate_average_word_length(text):
    total_letters = 0
    word_count = 0
    for word in text.split():
        letters = 0
        for char in word:
            if char.isalnum():
                letters += 1
        if letters > 0:
            total_letters += letters
            word_count += 1

    if word_count == 0:
        return 0
    else:
        return total_letters / word_count


def count_paragraphs(text):
    if text.strip() == "":
        return 1
    count = 0
    for block in text.split("\n\n"):
        if block.strip() != "":
            count += 1
    return count


def count_sentences(text):
    count = 0
    previous_char = ""
    for char in text:

        if char in ".!?" and previous_char not in ".!?":
            count += 1
        previous_char = char

    if count == 0:
        return 1
    return count


def main():
    file = open(ARTICLE_FILE, "r", encoding="cp1252")
    article = file.read()
    file.close()

    print("=== News Article Analysis ===")
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))

    search_word = input("\nEnter a word to count / press Enter to quit: ")
    while search_word != "":
        count = count_specific_word(article, search_word)
        print("'" + search_word + "' appears", count, "time(s) in the article.")
        search_word = input("Enter another word (or press Enter to quit): ")

    print("Goodbye!")


if __name__ == "__main__":
    main()