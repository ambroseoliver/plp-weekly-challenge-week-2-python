# Ask for the user's input 
user_input = input("Enter numbers separated by space: ")

# split the string to individual number string
num_strings = user_input.split()

#convert the string to integers using list comprehension
numbers = [int(num) for num in num_strings]

# convert string to intergers uisng list comprehension
numbers = [int(num) for num in num_strings] 

# find the total of the numbers
total = sum(numbers)

# print results 
print("Your numbers:", numbers)
print("Sum:", total)

