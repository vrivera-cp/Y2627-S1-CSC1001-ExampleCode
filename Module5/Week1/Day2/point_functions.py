from classes import Point

def line_to_point(line: str) -> Point:
    clean_line = line.strip()
    data = clean_line.split()
    x = int(data[0])
    y = int(data[1])
    point = Point(x, y)
    return point

def read_points_from_file(path: str) -> list[Point]:
    output = []
    f = open(path, 'r')

    for line in f:
        output.append(line_to_point(line))

    f.close()
    return output
