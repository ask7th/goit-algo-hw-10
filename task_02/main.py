import numpy as np
import random
import scipy.integrate as spi

from visual import monte_carlo_visualization


def f(x):
    return x ** 2

a = 0
b = 2

def is_inside(x, y):
    return y <= f(x)


def monte_carlo_geometric(f, a, b, N):

    inside = 0

    for _ in range(N):
        x = random.uniform(a, b)
        y = random.uniform(0, f(b))

        if is_inside(x, y):
            inside += 1

    rectangle_area = (b - a) * f(b)

    return (inside / N) * rectangle_area


N = int(input("Введіть кількість точок: "))
result_mc = monte_carlo_geometric(f, a, b, N)

# Інтеграл
result, error = spi.quad(f, a, b)

# аналітично
analytical = 8 / 3

print(f"Площа за методом Монте-Карло: {result_mc}")
print("Інтеграл: ", result, error)
print("Аналітично:", analytical)


monte_carlo_visualization(f, a, b, N)