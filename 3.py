import math

position = [2.0, 2.0]
epsilon = 0.001


def f(x1, x2):
    return 3 * (x1 ** 2) - 3 * x1 * x2 + 4 * (x2 ** 2) - 2 * x1 + x2


def grad(x1, x2):
    df_dx1 = 6 * x1 - 3 * x2 - 2
    df_dx2 = -3 * x1 + 8 * x2 + 1
    return [df_dx1, df_dx2]


def hessian(x1, x2):
    # Вторые производные (Гессиан). Для квадратичной функции они постоянны.
    d2f_dx1x1 = 6
    d2f_dx1x2 = -3
    d2f_dx2x1 = -3
    d2f_dx2x2 = 8
    return [[d2f_dx1x1, d2f_dx1x2],
            [d2f_dx2x1, d2f_dx2x2]]


def norm(g):
    return math.sqrt(g[0] ** 2 + g[1] ** 2)


def invert_2x2(H):
    # Считаем определитель матрицы 2х2
    det = H[0][0] * H[1][1] - H[0][1] * H[1][0]

    if det == 0:
        raise ValueError("Определитель равен нулю. Матрица не имеет обратной!")

    # Формируем обратную матрицу по правилу
    return [
        [H[1][1] / det, -H[0][1] / det],
        [-H[1][0] / det, H[0][0] / det]
    ]


def multiply_matrix_vector(M, v):
    # Умножение матрицы 2x2 на вектор-столбец
    return [
        M[0][0] * v[0] + M[0][1] * v[1],
        M[1][0] * v[0] + M[1][1] * v[1]
    ]


height = f(*position)
iterations = 1

while True:
    g = grad(*position)
    g_norm = norm(g)

    print(f"\n--- Итерация {iterations} ---")
    print(f"Старт: {position} | Текущая высота: {height}")
    print(f"Градиент: {g} | Норма: {g_norm}")

    if g_norm <= epsilon:
        print(f"  [!] Норма градиента {g_norm} <= {epsilon}. Достигнут минимум!")
        break

    # 1. Получаем матрицу Гессе в текущей точке
    H = hessian(*position)

    # 2. Вычисляем обратную матрицу
    H_inv = invert_2x2(H)

    print(f"  Матрица Гессе: {H}")

    # 3. Рассчитываем шаг Ньютона: (Дельта X) = (H_inv) * (Градиент)
    delta_x = multiply_matrix_vector(H_inv, g)

    print(f"  Вычисленный шаг (дельта X): {delta_x}")

    # 4. Делаем прыжок
    trial_pos = [position[0] - delta_x[0], position[1] - delta_x[1]]
    trial_height = f(*trial_pos)

    print(f"    * Успешный прыжок в новую точку: {trial_pos} | f = {trial_height}")

    position = trial_pos
    height = trial_height
    iterations += 1

    # Защита от бесконечного цикла
    if iterations > 1000:
        print("Превышен лимит итераций!")
        break

print(f"\n=== ИТОГ ===")
print(f"Конечная позиция: {position}")
print(f"Конечная высота: {height}")