text = input("Enter string: ")

count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print(text)
print("Vowels =", count)