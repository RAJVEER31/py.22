def positve_reverse_number(n):
    if n < 10:
        return n
    else:
        last_digit = n % 10
        return int(str(last_digit) + str(positve_reverse_number(n // 10)))
def reverse_number(n):
    if n < 0:
        return -positve_reverse_number(-n)
    else:
        return positve_reverse_number(n)
    
print("Enter a number to reverse:")
num = int(input())
reversed_num = reverse_number(num)
print("Reversed number is:", reversed_num)