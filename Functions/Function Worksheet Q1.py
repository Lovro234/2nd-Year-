def num_test(v1):
        if num > 10:
            return'Greater than 10'
        elif num < 10:
            return'Less than 10'
        elif num == 10:
            return'Equal to 10'
        return (num_test)
num = int(input('Enter a number:'))
print(num_test(num))