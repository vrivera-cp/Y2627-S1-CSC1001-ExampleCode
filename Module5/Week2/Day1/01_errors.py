# Syntax error
# x y z = 3x+-45*(==)

# Logical Error
def double(x: int) -> int:
    return 2 * x

print(double(3))

# Runtime Error
def divide_by_zero(x: int) -> int:
    return x / 0

print(divide_by_zero(100))
