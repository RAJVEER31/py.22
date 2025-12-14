def power_of_4(n):
    if n == 0:
        return 1
    else:
        return 4 * power_of_4(n - 1)
    
print("Enter a non-negative integer to compute 4 raised to that power:")
input_num = int(input())
result = power_of_4(input_num)
print(f"4 raised to the power of {input_num} is:", result)
