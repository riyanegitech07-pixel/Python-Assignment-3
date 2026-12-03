# Q12: Find the first and last occurrence of a character
text = input("Enter a string: ")
ch = input("Enter a character: ")

if len(ch) == 1:
    print("First occurrence index:", text.find(ch))
    print("Last occurrence index:", text.rfind(ch))
else:
    print("Please enter exactly one character.")
