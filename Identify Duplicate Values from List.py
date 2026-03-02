numbers = [1, 2, 3, 2, 4, 5, 1, 6, 3]
duplicates = []
unique_items = []

for num in numbers:
    if num not in unique_items:
        unique_items.append(num)
    elif num not in duplicates:
        duplicates.append(num)

print("List mein duplicate values hain:", duplicates)