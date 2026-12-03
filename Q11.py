# Q11: Count occurrences of a particular character
text = input("Enter a string: ")
ch = input("Enter the character to count: ")

if len(ch) == 1:
    print("Occurrences:", text.count(ch))
else:
    print("Please enter exactly one character.")
