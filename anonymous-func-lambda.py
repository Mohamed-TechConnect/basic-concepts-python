# create a lambda function that takes a number as input and returns "Even" if it's even, otherwise returns "odd"

isEvenOrOdd = lambda num : 'Even' if num % 2 == 0 else 'Odd'

result = isEvenOrOdd(6)
print('result :: ', result)