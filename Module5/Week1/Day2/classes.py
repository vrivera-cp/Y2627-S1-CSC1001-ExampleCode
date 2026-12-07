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


class Song:
    def __init__(self, name: str, artists: list[str], duration: float) -> None:
        self.name = name
        self.artists = artists
        self.duration = duration

    def __repr__(self) -> str:
        return f'Song(name=\'{self.name}\',artists={repr(self.artists)}),duration={self.duration})'

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, Song) and
            self.name == other.name and
            self.artists == other.artists and
            self.duration == other.duration
        )
