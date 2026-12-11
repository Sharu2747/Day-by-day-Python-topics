numbers = [45, 12, 89, 23, 5, 67]

Largest=numbers[0]
Smallest=numbers[0]

for num in numbers:
    if num > Largest:
        Largest=num
    elif num< Smallest:
        Smallest=num

print(Largest)
print(Smallest)