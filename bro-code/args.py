def multiply(*numbers):
    total = 1
    for number in numbers:
        print(number)
        total = total * number
        total *= number
    return total


print(multiply(2, 5, 7, 1, 3,))
