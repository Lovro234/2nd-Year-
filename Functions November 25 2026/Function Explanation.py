def some_function(var1):
    num_modified = var1 * 5
    return num_modified
number = input('Enter a number')
number = float(number)
value = some_function(number)
print(value)