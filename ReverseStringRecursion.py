def reverse_string(s):
    if len(s) == 0:
        return s
    else:
        return s[-1] + reverse_string(s[:-1])
print("Enter a string to reverse:")
input_str = input()
reversed_str = reverse_string(input_str)
print("Reversed string is:", reversed_str)
