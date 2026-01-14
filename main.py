def main():
    import sys

    print(sys.argv)
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    #this prints the whole text
    print("============ BOOKBOT ============")
    book_path = sys.argv[1]
    print(f"Analyzing book found at {book_path}...")
    text = get_book_text(book_path)
    #print(text)

    #this is the total word count
    print("----------- Word Count ----------")
    totalwords = word_count(text)
    print(f"Found {totalwords} total words")

    #this is the count of characters
    totalchar = char_count(text)
    #print(f"{totalchar}")

    #this is the list of all characters and how many 
    print("--------- Character Count -------")
    totallist = char_list(text)
    for i in totallist:
        if i["char"].isalpha() == True:
            print(f'{i["char"]}: {i["num"]}')
    print("============= END ===============")


def get_book_text(path):
    with open(path) as f:
        return f.read()

from stats import word_count 
from stats import char_count
from stats import char_list
from stats import sort_on

main()