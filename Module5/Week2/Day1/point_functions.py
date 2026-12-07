from classes import Point

def read_line(line: str) -> Point:
    data = line.strip().split()

    x = int(data[0])
    y = int(data[1])

    point = Point(x, y)

    return point
