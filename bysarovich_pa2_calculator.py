firstnumber =int(input(f"please enter the first number "))
secondnumber = int(input(f'please eneter a second number '))
numbers = [firstnumber, secondnumber]
total = 0
for value in numbers:
    total += value
print(f'the total numbers total is {total}')