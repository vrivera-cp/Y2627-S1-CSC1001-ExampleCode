f = open('hello.txt', 'r')

line = f.readline()
while line != "":
    print(line, end='') # vs print(line, end='')
    line = f.readline()

f.close()