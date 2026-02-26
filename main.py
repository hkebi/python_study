def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python Study."


def add(a: int | float, b: int | float) -> int | float:
    return a + b


def fibonacci(n: int) -> list[int]:
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


if __name__ == "__main__":
    print(greet("World"))
    print(f"2 + 3 = {add(2, 3)}")
    print(f"Fibonacci(10) = {fibonacci(10)}")
