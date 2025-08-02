#Program 1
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



#Program 2
# create a tuple of book name 
favorite_books = (
    "The Alchemist",
    "Rich Dad Poor Dad",
    "Atomic Habits",
    "1984",
    "Think and Grow Rich"
)

# Step 2: Print each book using a for loop
print("My Favorite Books:")
for book in favorite_books:
    print(book)
# Step 3: Print the total number of books
print("Total number of books:", len(favorite_books))


# Program 3 
# ask for input from the user
name= input("Enter your name: ")
age = input("Enter your age: ")
color = input("Enter your favorite color: ")
# create a dictionary with the user input
user_info = {
    "name": name,
    "age": age,
    "favorite_color": color
}

# print the user information
print("User Information:")  
print(user_info)

# Program 4
# Step 1: Get first set of numbers
input1 = input("Enter first set of numbers (space-separated): ")
set1 = set(int(x) for x in input1.split())

# Step 2: Get second set
input2 = input("Enter second set of numbers (space-separated): ")
set2 = set(int(x) for x in input2.split())

# Step 3: Find common elements
common = set1.intersection(set2)

# Step 4: Show result
print("Common elements:", common)



# Program 5
# Step 1: Create a list of words
words = ["banana", "dog", "table", "code", "python", "sun"]

# Step 2: Use list comprehension to filter odd-length words
odd_length_words = [word for word in words if len(word) % 2 != 0]

# Step 3: Show the result
print("Words with odd number of characters:", odd_length_words)
