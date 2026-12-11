numbers = [10, 15, 20, 25, 30, 35, 40]

Even_Numbers=[]
Odd_numbers=[]

for num in numbers:
    if num %2==0:
        Even_Numbers.append(num)

    else:
        Odd_numbers.append(num)

print(Even_Numbers)
print(Odd_numbers)