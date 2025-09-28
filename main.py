
import sys
from stats import num_words, count_char, get_book_text, sort_dict

def main():

    if len(sys.argv) < 2 :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    count_words = num_words(book_path)
    print(f"Found {count_words} total words")
    print("--------- Character Count -------")
    book_text = get_book_text(book_path)
    char_dict = count_char(book_text)
    sort_dict(char_dict)
    print("============= END ===============")



main()

