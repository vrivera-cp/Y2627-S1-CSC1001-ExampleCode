def grade(score: float):
    if score >= 90.0:
       return "A"
    elif score >= 80.0:
       return "B"
    elif score >= 70.0:
       return "C"
    else:
       return "?"

letter = grade(84.0)
print(letter)