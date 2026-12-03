# Q26: Create a list of 10 numbers and display all elements
numbers = []

for i in range(10):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("List elements:", numbers)
