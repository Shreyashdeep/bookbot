from stats import count_words, count_char, chars_dict_to_sorted_list
import sys
    
def main():
    # book_path="books/frankenstein.txt"
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        # print(sys.argv[1])
        sys.exit(1)
    book_path = sys.argv[1]
    # print(book_path)
    text=get_book_text(book_path)
    num_words=count_words(text)
    print(f"Found {num_words} total words")
    chars_dict=count_char(text)
    print(chars_dict)
    chars_sorted_list= chars_dict_to_sorted_list(chars_dict)
    print_report(book_path, num_words, chars_sorted_list)

    # count_char(text)

def get_book_text(path):
    with open(path) as f:
        return f.read()


def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


main()