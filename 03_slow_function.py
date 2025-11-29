import math


@profile
def compute_squares(n):
    result = []
    for i in range(n):
        result.append(i * i)
    return result


@profile
def compute_roots(n):
    result = []
    for i in range(n):
        result.append(math.sqrt(i))
    return result


@profile
def slow_function(n):
    squares = compute_squares(n)
    roots = compute_roots(n)
    return sum(squares) + sum(roots)


if __name__ == "__main__":
    slow_function(10000)
