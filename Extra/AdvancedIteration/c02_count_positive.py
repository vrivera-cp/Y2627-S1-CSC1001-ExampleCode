def count_positive(numbers):
    count = 0

    for number in numbers:
        if number > 0:
            count += 1
    
    return count

print(count_positive([1, 1, -999]))

