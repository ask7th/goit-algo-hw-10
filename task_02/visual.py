import numpy as np
import matplotlib.pyplot as plt


def monte_carlo_visualization(f, a, b, N):
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # випадкові точки
    x_rand = np.random.uniform(a, b, N)
    y_rand = np.random.uniform(0, f(b), N)

    # точки під кривою
    under = y_rand <= f(x_rand)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)
    
    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    # точки Монте-Карло
    plt.scatter([], [], color='white', s=1, label=f'Monte Carlo points (N={N})')

    plt.scatter(x_rand[under], y_rand[under],
                color='green', s=5, label='inside')
    plt.scatter(x_rand[~under], y_rand[~under],
                color='red', s=5, label='outside')

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    
    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')

    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.legend()
    plt.grid()
    plt.show()

