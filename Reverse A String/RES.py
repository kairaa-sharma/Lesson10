# Input a word or sentence
A = input("Please enter your own string:")

string2 = ('')
# Loop for printing in reverse
for i in A:
    string2 = i + string2

print("\n The Original String =", A)
print("\n The Reversed String =", string2)