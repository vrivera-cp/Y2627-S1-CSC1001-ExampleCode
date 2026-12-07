def fold(items, initial):
    output = initial

    for item in items:
        output = some_function(output, item)

    return output

