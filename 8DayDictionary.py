n = int(input())
phoneBook = {}
for i in range(n):
    name,number = input().split(" ")
    phoneBook[name] = number

while True:
    try:
        queries = input()
        print(f"{queries}={phoneBook[queries]}" if queries in phoneBook else "Not found")
    except EOFError:
        break
