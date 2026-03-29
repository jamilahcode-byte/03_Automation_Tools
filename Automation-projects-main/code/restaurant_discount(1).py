print("=" * 30)
print("=== RESTAURANT discount calculator ===")
print("=" * 30)

#create menu item 
item_menu = {
  "pizz" : 200,
  "meat" : 150,
  "sandwich" : 100,
  "burglar" : 250,
    }

def subtotal_func(item, quantity):
  subtotal = item_menu[item] * quantity
  return subtotal

def discount_subtotal_func(subtotal, discount):
  #calculate discount amount 
  discount_amount = subtotal * (discount / 100)
  #calculator after discount amount
  subtotal_discount = subtotal - discount_amount
  return subtotal_discount

def tax_subtotal_func(discount_subtotal, tax):
  tax_amount = discount_subtotal * (tax / 100) 
  total = discount_subtotal + tax_amount
  return total 
 
#combine functionality 
def calculator_item_menu_func():
  for index, (item, cost) in enumerate(item_menu.items(), 1):
      print(f"{index}.{item} : ${cost}")
  item = input("Enter your item: ").lower()
  quantity = int(input(f"Enter your quantity {item}: "))
  
  if item not in item_menu.keys():
      print("sorry we don't have this item " )
      exit()
  #calling function and calculating subtotal 
  subtotal = subtotal_func(item, quantity)
  
  #calling discount_subtotal function 
  discount = int(input("Enter the discount percentage: "))
  discount_subtotal = discount_subtotal_func(subtotal, discount)
  
  #calling tax_subtotal 
  tax = int(input("Enter the tax percentage: "))
  tax_subtotal = tax_subtotal_func(discount_subtotal, tax)
  
  #display all step of totals 
  print(f"The item: {item}\nThe quantity: {quantity}")
  print(f"The subtotal: {subtotal}")
  print(f"The discount subtotal: {discount_subtotal}")
  print(f"The tax subtotal: {tax_subtotal}")

  
    
calculator_item_menu_func()