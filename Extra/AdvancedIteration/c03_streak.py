def streak(text: str) -> int:
    current_streak = 0
    previous = None
    longest_streak = 0

    for character in text:
        if character != previous:
           current_streak = 1
        else:
           current_streak += 1

        if current_streak > longest_streak:
           longest_streak = current_streak
         
        previous = character

    return longest_streak

print(streak("aabbbcchfhgcbbbcccbbbcccccbgjjddddddddddvbb"))
