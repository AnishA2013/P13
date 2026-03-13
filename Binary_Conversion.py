decimal_number = int(input("Enter a decimal number: "))
binary_number = ""
temp = decimal_number

if decimal_number == 0:
    binary_number = "0"
else:
    while decimal_number > 0:
        rem = decimal_number % 2
        binary_number = str(rem) + binary_number
        decimal_number = decimal_number // 2

print("The binary representation of", temp, "is:", binary_number)