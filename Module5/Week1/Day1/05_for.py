import sys

# f = open('hello.txt', 'r')
#
# for line in f:
#     print(line, end='') # or sys.stdout.write(line)
#
# f.close()
#
#

with open('hello.txt', 'r') as f:
    for line in f:
        print(line, end='')
