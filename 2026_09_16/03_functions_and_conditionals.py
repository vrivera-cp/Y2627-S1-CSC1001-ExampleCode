def in_range(value: int, min: int, max: int) -> bool:
    within = False

    if value <= max and value >= min :
            within = True

    return within

normal = in_range(3, 1, 4)

abnormal = in_range(3, 4, 1)

third = in_range(40, 20, 30)

pass