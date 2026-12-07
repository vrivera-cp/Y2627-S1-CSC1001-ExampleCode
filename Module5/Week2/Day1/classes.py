class Point:
   def __init__(self, x: int, y: int) -> None:
       self.x = x
       self.y = y

   def __repr__(self) -> str:
       return f'Point(x={self.x},y={self.y})'

   def __eq__(self, other: object) -> bool:
       return (
           isinstance(other, Point) and
           self.x == other.x and
           self.y == other.y
       )
