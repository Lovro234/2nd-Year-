def some_function(number, number2):
    num_mod = number - number2
    return num_mod
number = int(input('Enter a number:'))
number2 = int(input('Enter a number:'))
value = some_function(number, number2)
print(value)