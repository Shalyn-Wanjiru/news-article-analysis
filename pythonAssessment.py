
import re


def count_specific_word(text, search_word):
    words = re.findall(r"\b[\w']+\b", text.lower())
    search_word = search_word.lower()
    count = words.count(search_word)
    return count


def identify_most_common_word(text):
    words = re.findall(r"\b[\w']+\b", text.lower())
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    if not word_count:
        return ""

    most_common = max(word_count, key=word_count.get)
    return most_common


def calculate_average_word_length(text):
    words = re.findall(r"\b[\w']+\b", text)
    total_length = 0

    for word in words:
        total_length += len(word)

    if len(words) == 0:
        return 0.0
    else:
        average = total_length / len(words)
        return float(average)


def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())
    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count

def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r'[.!?]+(?=\s|$)', text)
    return len(sentences)

def main():
    with open("article.txt", "r", encoding="utf-8") as file:
        article = file.read()

    while True:
        print("\nNEWS ARTICLE ANALYSIS")
        print("1. Count a specific word")
        print("2. Find the most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            search_word = input("Enter the word to search for: ")
            print("Word count:", count_specific_word(article, search_word))

        elif choice == "2":
            print("Most common word:", identify_most_common_word(article))

        elif choice == "3":
            print("Average word length:", calculate_average_word_length(article))

        elif choice == "4":
            print("Number of paragraphs:", count_paragraphs(article))

        elif choice == "5":
            print("Number of sentences:", count_sentences(article))

        elif choice == "6":
            print("Thank you for using News Article Analysis!")
            break

        else:
            print("Invalid choice. Please choose between 1 and 6.")


if __name__ == "__main__":
    main()
