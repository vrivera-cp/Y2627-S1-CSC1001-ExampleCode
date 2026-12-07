# Do some calculation
numbers = [1, 2, 3, 4]

total = 0
for number in numbers:
    total += number

# Write the data to a file
f = open("numberdata.txt", 'w')

print(f'Numbers: {numbers}', file=f)
print(f'Total:   {total:.2f}', file=f)

f.close()