s = input("Enter string: ")

n = len(s)

for i in range(n):
    if s[i] == s[n - i - 1]:
        print(i)
        break
else:
    print(-1)