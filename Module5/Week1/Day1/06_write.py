f = open("goodbye.txt", "w")

f.write("goodbye!\n")
f.write("goodbye again!\n")
f.write("goodbye again again!\n")
f.write("so long!\n")

x = 100
f.write(str(x))
f.write('\n')
f.write(f'{x}')

f.close()