import logging
#basic config
logging.basicConfig(level=logging.INFO)

#word counting function
def word_counter(text):
  """
  counts the number of words in a given text.
  param: str , return:int
  """
  words = text.split()
  return len(words)

#file reading and word counting 
def count_words_in_file(filename):
  """
  Reads a file and counts words.
  :param filename: str 
  :return: int or None
  """
  try:
    with open(filename, "r") as file:
      text = file.read()
    logging.info("file reading Successfully")
    return word_counter(text)
  except FileNotFoundError:
    logging.error("Error: File not found")
    return None
  except Exception as e:
  	logging.error(f"Error: {e}")


#User input handler 
def input_text():
  """
  Gets text input from the user and counts words 
  by using function word_counter
  input words: str 
  proccess word_counter: int
  """
  text = input("Enter your text: ")
  logging.info(f"Total words: {word_counter(text)}")

#file input handler
def input_file():
  """
  Gets filename from user, reads file and count words
  input filename: str 
  proccess count_words_in_file: int
  """
  filename = input("Enter filename: ")
  result = count_words_in_file(filename)
  if result is not None:
    logging.info(f"Total words in a file: {result}")

#main menu 
def main_menu():
  """
  function welcomes and combine all filinction together and takes from user choice.
  :input num: str 
  :procces function: str 
  :output words : int
  """
  print("-" * 30)
  print("=== WORD COUNTER TOOL ===".center(30))
  print("-" * 30)
  
  choice = input("Enter your choice number\n1. Input text manually \n2. uses a file \n==> ")
  
  if choice == "1":
    input_text()
  elif choice == "2":
    input_file()
  else:
    logging.warning("Invalid choose")
  

main_menu()