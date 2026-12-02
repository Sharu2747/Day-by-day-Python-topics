text = "programming"

count=0

for char in text:
    if char in 'aeiou':
        count=count+1
print("No of vowels:",count)