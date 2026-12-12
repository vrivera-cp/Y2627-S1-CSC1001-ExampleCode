items = [1, 2, 3]

try:
    value = int(input("Enter a number: "))
    
    index = 12 // value

    print(items[index])
except ValueError:
    print("Bad input")
except ZeroDivisionError:
    print("Bad value")
except IndexError:
    print("Bad Index")

print("All done!")
