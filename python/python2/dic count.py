numbers = [10, 20, 10, 30, 20, 10, 40]

count={}

for num in numbers:
    if num in count :
        count[num]=count[num]+1

    else:
        count[num]=1

print(count)