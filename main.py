print("Decimal to Binary Converter")

decimal_num = int(input("Enter a decimal number: "))

binary_str = ""

temp_num = decimal_num

if temp_num == 0:
    binary_str = "0"
else:
    while temp_num > 0:
        remainder = temp_num % 2
        binary_str = str(remainder) + binary_str
        temp_num = temp_num // 2

print(f"The binary version of {decimal_num} is: {binary_str}")