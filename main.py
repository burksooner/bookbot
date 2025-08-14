from stats import count_words, count_characters, sort
import sys

def get_book_text(book_path):
    with open(book_path) as file:
        return file.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    length = count_words(text)
    chars = count_characters(text)
    chars_s = sort(chars)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("--------- Word Count ----------")
    print(f"Found {length} total words")
    print("--------- Character Count -------")
    for char in chars_s:
        if not char['char'].isalpha():
            continue
        print(f"{char['char']}: {char['count']}")
    print("============ END ===============\n")

main()