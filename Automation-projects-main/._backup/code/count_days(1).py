

#get days from user
days = int(input("Enter numbers of days: "))

#calculate total months
months = days // 30 

#calculate total weeks
weeks = (days % 30) // 7 

#calculate remaining days 
remaining_days = (days % 30) % 7  

#display results 
print(f"The {days} days equal: {months} months and {weeks} weeks and {remaining_days} days")

# Ask user for total number of days
days = int(input("Enter number of days: "))

# Convert days into months (1 month = 30 days approx.)
months = days // 30

# Convert leftover days into weeks
weeks = (days % 30) // 7

# Remaining days after removing months and weeks
remaining_days = (days % 30) % 7

# Display result
print(f"The {days} days equal: {months} months and {weeks} weeks and {remaining_days} days")