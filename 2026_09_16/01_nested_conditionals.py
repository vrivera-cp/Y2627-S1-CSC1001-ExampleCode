from random import randint

roll = 20 # randint(1, 20)

print("start")
if roll > 1:
    if roll == 20:
        print("critically ", end="")
    print("effective")
else:
    print("not effective")
print("end")
