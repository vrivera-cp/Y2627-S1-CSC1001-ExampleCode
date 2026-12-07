while input("continue? ") == 'y':
    try:
        x = int(input("Enter a number: "))
        y = 100 / x
    except ValueError:
        print("not a number!")
    except ZeroDivisionError:
        print("Division by zero!")
    else:
        print(y)
    finally:
        print("Finished iteration here")

print("All done!")