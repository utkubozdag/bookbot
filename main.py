from stats import count_words, count_characters, chars_dict_to_sorted_list
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        text = get_book_text(book_path)
        sorted_counted_characters = chars_dict_to_sorted_list(text)
        main_report = ""
        
        for d in range(len(sorted_counted_characters)):
            if sorted_counted_characters[d]["char"].isalpha():
                letter = sorted_counted_characters[d]["char"]
                l_count = sorted_counted_characters[d]["num"]
                main_report += f"{letter}: {l_count} \n"
    
        print( "============ BOOKBOT ============" + "\n" + 
            f"Found {count_words(text)} total words." + "\n" + 
            "--------- Character Count -------" + "\n" + 
            f"{main_report}" )


def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

main()