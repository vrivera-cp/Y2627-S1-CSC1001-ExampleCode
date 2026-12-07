from sys import argv
from point_functions import read_line

if __name__ == '__main__':

    points = []

    file = open(argv[1], 'r')

    for line in file:
        point = read_line(line)
        points.append(point)

    file.close()

    for point in points:
        print(f'({point.x}, {point.y})')
