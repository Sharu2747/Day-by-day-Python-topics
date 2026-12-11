text = "madam"
reverse=""

for i in range (4,-1,-1):
        reverse = reverse + text[i]
if reverse==text:

        print("Palindrome")

else:
        print("not palindrome")