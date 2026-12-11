numbers = [25, 10, 85, 40, 60, 95, 30]

largest_number=numbers[0]

for number in numbers:
    if number>largest_number:
        largest_number=number

print(largest_number)