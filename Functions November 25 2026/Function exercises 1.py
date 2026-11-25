def some_function(number,number2):
    number2 = number + number2
    return number2
number = int(input('Enter a number:'))
number2 = int(input('Enter a number:'))
value = some_function(number,number2)
print(value)