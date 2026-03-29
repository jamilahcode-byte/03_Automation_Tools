import re , logging
logging.basicConfig(level=logging.INFO)
#DAY 3 THREE 

#step1 word counting function 
def word_counter(text):
  """ Counts the number of words in the given text """
  return len(text.split())

#step2 character counting function
def char_counter(text):
  """Counts total characters including spaces"""
  return len(text)

def char_counter_no_spaces(text):
  """Counts total characters excluding spaces"""
  return len(text.replace(" ", ""))

#step3 line counting function 
def line_counter(text):
  """Counts numbers of lines in the text"""
  return len(text.splitlines())

#step4 sentences counting function 
def sentence_counter(text):
  """
  counts the numbers of sentences in text.
  simple split by .,!,?
  """
  sentences = re.split(r"[.!?]+", text.strip())
  se = [se for se  in sentences if se.strip() != ""]
  return len(se)

#step5 Text Analyzer function
def analyze_text(text):
  """
  Generates a text analysis report with words, character,lines and sentence.
  """
  print("=== TEXT ANALYSIS REPORT ===".center(30))
  logging.info(f"Words: {word_counter(text)}")
  logging.info(f"Characters: {char_counter(text)}")
  logging.info(f"Characters (no spaces): {char_counter_no_spaces(text)}")
  logging.info(f"Lines: {line_counter(text)}")
  logging.info(f"sentences: {sentence_counter(text)}")
  
#step6 File reading function
def read_file(filename):
  """
  reads text from a file.
  if file not exist found
  returns text strings or None
  """
  try:
    with open(filename, "r") as file:
      text = file.read()
    logging.info("file reading Successfully")
    return text
  except FileNotFoundError:
    logging.error("Error: File not found")
    return None
  except Exception as e:
  	logging.error(f"Error: {e}")
  	return None

#step7  user inputs handling 
def manual_input():
  """manuals text input from user"""
  text = input("Enter your text: ")
  analyze_text(text)

def file_input():
  """ manually file input from user"""
  filename = input("Enter filename: ")
  text = read_file(filename)
  if text and text is not None:
    analyze_text(text)

#main menu 
def main_menu():
  """
  function welcomes and combine all filinction together and takes from user choice.
  :input num: str 
  :procces function: str 
  :output words : int
  """
  print("-" * 30)
  print("=== Text Analyzer TooL ===".center(30))
  print("-" * 30)
  
  choice = input("Enter your choice number\n1. Input text manually \n2. uses a file \n==> ")
  
  if choice == "1":
    manual_input()
  elif choice == "2":
  	file_input()
  else:
    logging.warning("Invalid choose")
  

main_menu()