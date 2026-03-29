#step1 plan function
def reverse_text(text):
  reversed_text = ""
  for char in text:
    reversed_text = char + reversed_text 
  #logic to reverse text 
  return reversed_text

def main():
  print("Welcome to Text Reverser!\n")
  user_input = input("Enter any text: ")
  
  reversed_result = reverse_text(user_input)
  print("\nReversed Text:", reversed_result)

if __name__ == "__main__":
    main()