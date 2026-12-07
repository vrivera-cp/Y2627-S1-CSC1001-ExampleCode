emeralds = int(input(""))


if emeralds > 32:
    item = "Diamond Pickaxe"
elif emeralds > 16:
    item = "Iron Pickaxe"
else:
    item = ""

print(item)
