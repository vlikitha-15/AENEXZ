def string_length(text):
    count = 0
    for char in text:
        count = count + 1
    return count

s = input("Enter a string: ")
print("Length of string is:", string_length(s))