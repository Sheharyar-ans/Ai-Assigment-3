my_list = ["Apple", "Orange", 42, "Mango"]
has_numeric = False

for item in my_list:
    if isinstance(item, (int, float)):
        has_numeric = True
        break

if has_numeric:
    print("List mein numeric value maujood hai.")
else:
    print("List mein koi numeric value nahi hai.")