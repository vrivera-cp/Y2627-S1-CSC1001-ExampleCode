from sys import argv


def sum_file(path: str) -> int | None:
    total = 0
    f = open(path, 'r')
    try:
        for line in f:
            total += int(line.strip())
        return total
    except:
        print("Error reading file")
        return None
    finally:
        f.close()

print(sum_file(argv[1]))