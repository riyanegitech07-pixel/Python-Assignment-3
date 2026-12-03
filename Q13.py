# Q13: Check whether a string starts and ends with a particular character
text = input("Enter a string: ")
ch = input("Enter a character: ")

if len(ch) == 1:
    print("Starts with character:", text.startswith(ch))
    print("Ends with character:", text.endswith(ch))
else:
    print("Please enter exactly one character.")
