import pyperclip
import time
import sys
from meaningless.utilities.exceptions import InvalidSearchError
from bible_copier.core import fetch_passage

def main():
    """
    Interactive CLI for Bible Copier.
    """
    while True:
        verse_reference = input("Enter a Bible verse reference such as '2 Peter 1:5-11 (NIV)'\n")
        
        try:
            parts, verse_input, translation = fetch_passage(verse_reference)
            
            if parts is None:
                if not prompt_retry():
                    break
                continue
                
            verses = f'{"".join(parts)}\n{verse_input.strip().title()} ({translation.strip().upper()})'
            pyperclip.copy(verses)
            time.sleep(0.1)
            print("Successfully copied!")
            print()
            print(verse_input)
            print(verses)
            break
            
        except (InvalidSearchError, Exception) as e:
            print(f"Error: {e}")
            if not prompt_retry():
                break

def prompt_retry():
    go_again = input("No text found or error occurred. Would you like to try again? (Y for yes, any other key to exit)\n")
    return go_again.lower().strip() == "y"

if __name__ == "__main__":
    main()
