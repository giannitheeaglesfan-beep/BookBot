import sys

from stats import number_of_words
from stats import lowercase
from stats import chars_dict_to_sorted_list

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def print_report(book_path, word_count, char_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for name, number in char_list:
        if name.isalpha() == True:
           print(f"{name}: {number}")

    print("============= END ===============")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]

    text = get_book_text(book_path)
    num_words = number_of_words(text)
    lowerit = lowercase(text)
    gtl = chars_dict_to_sorted_list(lowerit)
    print_report(book_path, num_words, gtl)

main()
