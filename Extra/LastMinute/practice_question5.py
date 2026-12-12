class Entry:
    def __init__(self, title: str, minutes: int) -> None:
        self.title = title
        self.minutes = minutes

def meets_minutes(entry: Entry, minutes: int) -> bool:
    if entry.minutes >= minutes:
        return True
    else:
        return False

def entry_filter(entries: list[Entry], minutes: int) -> list[Entry]:
    output = []

    for entry in entries:
        if meets_minutes(entry, minutes):
            output.append(entry)

    return output

