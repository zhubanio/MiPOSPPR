position = [2.0, 2.0]
step = 1.0


def f(x1, x2):
    return 3 * (x1 ** 2) - 3 * x1 * x2 + 4 * (x2 ** 2) - 2 * x1 + x2


def make_step(pos, dim, step, forward=True):
    new_pos = pos.copy()
    direction = 1 if forward else -1
    new_pos[dim] += step * direction
    return new_pos, f(*new_pos)


def one_way_search(pos, dim, step, old_height, forward=True):
    new_pos, new_height = make_step(pos, dim, step, forward)
    while new_height < old_height:
        old_height, pos = new_height, new_pos
        new_pos, new_height = make_step(pos, dim, step, forward)
    return pos, old_height


def one_axis(pos, dim, step, height):
    axis_name = "x1" if dim == 0 else "x2"
    print(f"  Ось {axis_name}:")

    backward_pos, backward_height = make_step(pos, dim, step, forward=False)
    print(f"    <- Шаг назад:  {backward_pos} | f = {backward_height}")

    forward_pos, forward_height = make_step(pos, dim, step, forward=True)
    print(f"    -> Шаг вперед: {forward_pos} | f = {forward_height}")

    if height <= backward_height and height <= forward_height:
        print(f"    * Улучшений нет. Остаемся на f = {height}")
        return pos, height

    forward_search = forward_height <= backward_height
    dir_str = "вперед" if forward_search else "назад"
    print(f"    * Движемся {dir_str}...")

    new_pos, new_height = one_way_search(pos, dim, step, height, forward=forward_search)
    print(f"    * Найдено локальное дно: {new_pos} | f = {new_height}")

    return new_pos, new_height


def iteration(pos, step, height):
    for dim in range(len(pos)):
        pos, height = one_axis(pos, dim, step, height)
    return pos, height


height = f(*position)
iterations = 1

while step > 0.001:
    print(f"\n--- Итерация {iterations} ---")
    print(f"Старт: {position} | Текущая высота: {height} | Шаг: {step}")

    new_pos, new_height = iteration(position, step, height)

    if new_pos == position:
        step = step / 2
        print(f"  [!] Точка не изменилась. Дробим шаг: h = {step}")

    position = new_pos
    height = new_height
    iterations += 1

    if iterations > 10000:
        print("Превышен лимит итераций!")
        break

print(f"\n=== ИТОГ ===")
print(f"Конечная позиция: {position}")
print(f"Конечная высота: {height}")