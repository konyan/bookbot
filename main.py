from stats import get_num_words, count_characters, sorted_char_counts
import sys


def get_book_text(filePath):
    with open(filePath) as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filePath = sys.argv[1]
    file_contents = get_book_text(filePath)
    sentence = f"Found {get_num_words(file_contents)} total words"

    counts = count_characters(file_contents)
    char_sorted = sorted_char_counts(counts)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(sentence)
    print("--------- Character Count -------")
    for item in char_sorted:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")


main()
