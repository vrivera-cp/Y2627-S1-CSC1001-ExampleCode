from classes import Song
def line_to_song(line: str) -> Song:
    data = line.strip().split('\t')

    name = data[0]
    artists = data[1].split(',')
    duration = float(data[2])

    return Song(name, artists, duration)

def read_songs_from_file(path: str) -> list[Song]:
    songs = []

    with open(path) as file:
        for line in file:
            song = line_to_song(line)
            songs.append(song)

    return songs

songs = read_songs_from_file('top10_songs.txt')
print(songs)
