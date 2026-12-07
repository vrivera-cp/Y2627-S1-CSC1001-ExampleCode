def a() -> None:
    b()

def b() -> None:
    c()

def c() -> None:
    print(100 / 0)

a()