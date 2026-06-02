import math

position = [2.0, 2.0]
initial_step = 0.5
delta = 0.5
epsilon = 0.001


def f(x1, x2):
    return 3 * (x1 ** 2) - 3 * x1 * x2 + 4 * (x2 ** 2) - 2 * x1 + x2


def grad(x1, x2):
    df_dx1 = 6 * x1 - 3 * x2 - 2
    df_dx2 = -3 * x1 + 8 * x2 + 1
    return [df_dx1, df_dx2]


def norm(g):
    return math.sqrt(g[0] ** 2 + g[1] ** 2)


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

    step = initial_step
    trial_pos = [position[0] - step * g[0], position[1] - step * g[1]]
    trial_height = f(*trial_pos)

    print(f"  Пробный шаг h = {step}:")
    print(f"    -> Точка: {trial_pos} | f = {trial_height}")

    while trial_height >= height:
        print(f"    * Улучшений нет ({trial_height} >= {height}). Дробим шаг: h = {step * delta}")
        step *= delta
        trial_pos = [position[0] - step * g[0], position[1] - step * g[1]]
        trial_height = f(*trial_pos)
        print(f"  Пробный шаг h = {step}:")
        print(f"    -> Точка: {trial_pos} | f = {trial_height}")

    print(f"    * Успешно! {trial_height} < {height}. Переходим в новую точку.")

    position = trial_pos
    height = trial_height
    iterations += 1

    if iterations > 10000:
        print("Превышен лимит итераций!")
        break

print(f"\n=== ИТОГ ===")
print(f"Конечная позиция: {position}")
print(f"Конечная высота: {height}")