from sys import argv

from classes import Point
from point_functions import *

points = read_points_from_file(argv[1])

width = max([point.x for point in points]) + 1
height = max([point.y for point in points]) + 1

for y in range(height):
    for x in range(width):
        string = '  '
        if Point(x, y) in points:
            string = '██'
        print(string, end='')
    print() # Next line

