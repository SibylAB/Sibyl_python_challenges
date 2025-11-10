def reverse_string(text):
    return text[::-1]

print(reverse_string("hello python"))

def reverse_string_with_try(s):
    try:
        reversed_str = ""
        for char in s:
            reversed_str = char + reversed_str
        return reversed_str
    except TypeError:
        return " Error: Input must be a string!"

print(reverse_string_with_try("hello python"))  
print(reverse_string_with_try(12345))           
