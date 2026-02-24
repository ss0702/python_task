s = input("Enter password: ")

digit = 0
upper = 0
lower = 0
count = 0

for i in s:
    count = count + 1
    
    if '0' <= i <= '9':
        digit = 1
    if 'A' <= i <= 'Z':
        upper = 1
    if 'a' <= i <= 'z':
        lower = 1

if count >= 8 and digit and upper and lower:
    print("STRONG")
else:
    print("WEAK")