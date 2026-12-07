# exercise.py

from random import randint

def draw_card(suits: int, value_min: int, value_max) -> None:
    suit = randint(1, suits)
    value = randint(value_min, value_max)

    print('Suit:', suit)
    print('Value:', value)

print('Suit Table:')
print('\t♠\t♥\t♦\t♣')
print('\t1\t2\t3\t4')

draw_card(4, 2, 10)
pass