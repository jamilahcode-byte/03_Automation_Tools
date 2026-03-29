from collections import Counter
import logging
import re
import os

# --- Setup Logging ---
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


# --- Step 1: Basic Text Counters ---
def word_counter(text):
    """Counts number of words in text"""
    return len(text.split())


def char_counter(text):
    """Counts total characters including spaces"""
    return len(text)


def char_counter_no_spaces(text):
    """Counts total characters excluding spaces"""
    return len(text.replace(" ", ""))


def line_counter(text):
    """Counts number of lines"""
    return len(text.splitlines())


def sentence_counter(text):
    """Counts number of sentences (split by ., !, ?)"""
    sentences = re.split(r"[.!?]+", text.strip())
    return len([s for s in sentences if s.strip()])


# --- Step 2: Most Frequent Words ---
def most_frequent_words(text, top_num=5):
    """Return top N most frequent words"""
    words = text.lower().split()
    words = [word.strip(".,!?:()[];") for word in words if word.strip()]
    counter = Counter(words)
    return counter.most_common(top_num)


# --- Step 3: Analyze Text ---
def analyze_text(text):
    logging.info("-" * 40)
    logging.info("=== Text Analyzer Tool ===".center(40))
    logging.info("-" * 40)

    logging.info(f"Words: {word_counter(text)}")
    logging.info(f"Characters: {char_counter(text)}")
    logging.info(f"Characters (no spaces): {char_counter_no_spaces(text)}")
    logging.info(f"Lines: {line_counter(text)}")
    logging.info(f"Sentences: {sentence_counter(text)}")

    logging.info("\nTop 5 Most Frequent Words:")
    for word, count in most_frequent_words(text, 5):
        logging.info(f"{word}: {count} times")

    return text  # return text for saving if needed


# --- Step 4: Input Handling ---
def manual_input():
    """Take manual text input"""
    text = input("Enter your text:\n")
    return analyze_text(text)


def read_file(filename):
    """Read text from a file safely"""
    try:
        with open(filename, "r") as file:
            text = file.read()
        logging.info("File read successfully")
        return text
    except FileNotFoundError:
        logging.error("Error: File not found")
    except PermissionError:
        logging.error("Error: File access denied")
    except OSError:
        logging.error("Error: File too large or OS error")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
    return None


def file_input():
    """Read file input from user"""
    filename = input("Enter filename: ")
    text = read_file(filename)
    if text:
        return analyze_text(text)
    return None


# --- Step 5: Save Results ---
def analyze_result_save(filename_result, result):
    """Save analysis results to a file"""
    if os.path.exists(filename_result):
        logging.warning(f"The file '{filename_result}' already exists")
        return
    try:
        with open(filename_result, "w") as file:
            file.write(f"{result}\n\n")
        logging.info(f"✅ File saved successfully: {filename_result}")
    except PermissionError:
        logging.critical("File access denied")
    except OSError:
        logging.critical("File error or no space")
    except Exception as error:
        logging.error(f"Error saving file: {error}")


def file_to_save_name(result):
    """Prompt user to save analysis result"""
    filename_result = input("Enter filename to save result: ")
    analyze_result_save(filename_result, result)


# --- Step 6: Main Menu ---
def main_menu():
    logging.info("=" * 40)
    logging.info("=== Text Analyzer Tool ===".center(40))
    logging.info("=" * 40)

    while True:
        choice = input(
            "Enter your choice number:\n"
            "1. Input text manually\n"
            "2. Read text from file\n"
            "3. Exit\n==> "
        )

        if choice == "1":
            result = manual_input()
            response = input("Do you want to save result to file? ('yes' or 'no'): ").lower().strip()
            if response == "yes":
                file_to_save_name(result)
            elif response == "no":
                logging.info("Result not saved")
            else:
                logging.warning("Invalid choice!")

        elif choice == "2":
            result = file_input()
            if result:
                response = input("Do you want to save result to file? ('yes' or 'no'): ").lower().strip()
                if response == "yes":
                    file_to_save_name(result)
                elif response == "no":
                    logging.info("Result not saved")
                else:
                    logging.warning("Invalid choice!")

        elif choice == "3":
            logging.info("Thank you for using Analyzer Text Tool!")
            break
        else:
            logging.warning("Invalid choice. Please select 1, 2, or 3.")


# --- Entry Point ---
if __name__ == "__main__":
    main_menu()