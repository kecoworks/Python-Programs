n = input("Enter Name 1 :").lower().replace(" ", "")
n1 = input("Enter Name 2 :").lower().replace(" ", "")
g = input("Enter Gender :").lower()
g1 = input("Enter Gender :").lower()
l = list(n)
l1=list(n1)
for letter in l[:]:   
    if letter in l1:
        l.remove(letter)
        l1.remove(letter)
print("Remaining letters in name 1:", l)
print("Remaining letters in name 2:", l1)
count = len(l) + len(l1)
print("Total remaining letters:", count)
flames = ["F", "L", "A", "M", "E", "S"]
i = 0
while len(flames) > 1:
    i = (i+count-1)%len(flames)
    flames.pop(i)
result = flames[0]
meanings = {
    "F": "Friends",
    "L": "Love",
    "A": "Affection",
    "M": "Marriage",
    "E": "Enemy",
    "S": "Siblings"
}
print("Result:", meanings[result])
if result == "M" or result == "L" or result == "A":
    if (g == g1):
        print("Oops, Something Else")
    else :
        print("Perfect Match, Enjoy!!")
else :
    print("Not a Match")
print("Thank You")

