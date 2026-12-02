numbers = [10, 25, 85, 40, 60, 95, 30]

largest=numbers[0]
second_largest=numbers[0]

for num in numbers:
    if num>largest:
        second_largest=largest
        largest=num
    elif num > second_largest:
        num=second_largest
print(second_largest)