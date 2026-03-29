
def word_counter(text):
  words = text.split()
  return len(words)

def count_words_in_file(filename):
  try:
    with open(filename, "r") as file:
      text = file.read()
      return word_counter(text)
  except FileNotFoundError:
    print("Error: file not found!")
    return None

def main():
  print("=== WORD COUNTER TOOL ===")
  
  choice = input("Enter your choice:\n1. Input text manually\n2. Use a file\n->>")
  
  if choice == "1":
    text = input("Enter your text: ")
    print("Total words:", word_counter(text))
  elif choice == "2":
    filename = input("Enter filename: ")
    result = count_words_in_file(filename)
    print("Tital words in files:", result)
  else:
    print("Invalid choice")
    
if __name__ == "__main__":
    main()