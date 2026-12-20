"""Приложение для работы с двумерным массивом (меню, NumPy)."""
import numpy as np


def ask_int(question, lo=None, hi=None):
    """Запрашивает целое число, пока пользователь не введёт корректное."""
    while True:
        raw = input(question).strip()
        try:
            item = int(raw)
        except ValueError:
            print('Нужно ввести целое число.')
            continue
        if lo is not None and item < lo:
            print(f'Число должно быть не меньше {lo}.')
            continue
        if hi is not None and item > hi:
            print(f'Число должно быть не больше {hi}.')
            continue
        return item


def matrix_ready(ctx):
    """Проверяет, создан ли массив."""
    if ctx['matrix'] is None:
        print('Сначала создайте массив (пункты 1 и 2 главного меню).')
        return False
    return True


def menu_set_dims(ctx):
    """Запрашивает размеры и сбрасывает ранее созданный массив."""
    rows = ask_int('Количество строк (высота): ', lo=1)
    cols = ask_int('Количество столбцов (ширина): ', lo=1)
    ctx['dims'] = (rows, cols)
    ctx['matrix'] = None  # старый массив больше не подходит по размеру
    print(f'Размер установлен: {rows} x {cols}. Теперь создайте массив.')


def fill_by_hand(n_rows, n_cols):
    """Создаёт массив с ручным вводом элементов."""
    matrix = np.zeros((n_rows, n_cols), dtype=int)
    for row in range(n_rows):
        for col in range(n_cols):
            matrix[row, col] = ask_int(
                f'Элемент (строка {row + 1}, столбец {col + 1}): '
            )
    return matrix


def fill_random(n_rows, n_cols):
    """Создаёт массив случайных целых чисел от -100 до 100 включительно."""
    return np.random.randint(-100, 101, size=(n_rows, n_cols))


def menu_fill(ctx):
    """Предлагает способ заполнения массива."""
    if ctx['dims'] is None:
        print('Сначала введите размер массива (пункт 1).')
        return
    rows, cols = ctx['dims']
    while True:
        print('\n1. Вручную')
        print('2. Автоматически (случайные числа -100..100)')
        print('3. Назад')
        choice = input('Выберите способ: ').strip()
        if choice == '1':
            ctx['matrix'] = fill_by_hand(rows, cols)
            print('Массив создан.')
            return
        if choice == '2':
            ctx['matrix'] = fill_random(rows, cols)
            print('Массив создан.')
            return
        if choice == '3':
            return
        print('Нет такого пункта, попробуйте ещё раз.')


def menu_show(ctx):
    """Выводит созданный массив."""
    if not matrix_ready(ctx):
        return
    print('------ Ваш массив: ------')
    for row in ctx['matrix']:
        print(' '.join(f'{item:4d}' for item in row))
    print('-------------------------')


def negative_indexes(ctx):
    """Выводит индексы и значения отрицательных элементов."""
    matrix = ctx['matrix']
    indexes = np.argwhere(matrix < 0)
    if indexes.size == 0:
        print('Отрицательных элементов нет.')
        return
    print('Индексы отрицательных элементов (строка, столбец):')
    for row, col in indexes:
        print(f'  [{row}][{col}] = {int(matrix[row, col])}')


def odd_cross_sum(ctx):
    """Суммирует элементы с нечётными индексами строки и столбца."""
    matrix = ctx['matrix']
    rows, cols = matrix.shape
    total = 0
    count = 0
    for row in range(1, rows, 2):
        for col in range(1, cols, 2):
            total += int(matrix[row, col])
            count += 1
    if count:
        print(f'Сумма элементов на пересечении '
              f'нечётных строк и столбцов: {total}')
    else:
        print('В массиве нет строк и столбцов '
              'с нечётными индексами одновременно.')


def max_row_sum(ctx):
    """Показывает строку с максимальной суммой элементов."""
    matrix = ctx['matrix']
    line_sums = matrix.sum(axis=1)
    best = int(np.argmax(line_sums))
    print(f'Наибольшая сумма элементов ({int(line_sums[best])}) '
          f'в строке {best + 1}:')
    print(' '.join(str(int(value)) for value in matrix[best]))


def max_col_sum(ctx):
    """Показывает столбец с максимальной суммой элементов."""
    matrix = ctx['matrix']
    col_sums = matrix.sum(axis=0)
    best_value = int(col_sums.max())
    best_cols = [j + 1 for j, s in enumerate(col_sums) if int(s) == best_value]
    print(f'Наибольшая сумма элементов ({best_value}) '
          f'в столбце(ах): {", ".join(map(str, best_cols))}')
    for c in best_cols:
        column = [str(int(matrix[i, c - 1])) for i in range(matrix.shape[0])]
        print(f'  Столбец {c}:', ' '.join(column))


def positive_in_no_zero_rows(ctx):
    """Суммирует положительные элементы строк, в которых нет нулей."""
    matrix = ctx['matrix']
    total = 0
    used_rows = []
    skipped_rows = []
    for i in range(matrix.shape[0]):
        row = matrix[i]
        if np.any(row == 0):
            skipped_rows.append(i + 1)
            continue
        used_rows.append(i + 1)
        total += int(row[row > 0].sum())
    if used_rows:
        print(f'Сумма положительных элементов в строках без нулей: {total}')
        print('Учтены строки:', ', '.join(map(str, used_rows)))
    else:
        print('Нет строк, не содержащих нулей.')
    if skipped_rows:
        print('Пропущены строки с нулями:', ', '.join(map(str, skipped_rows)))


TASKS = {
    '1': ('Вывод индексов отрицательных элементов массива', negative_indexes),
    '2': ('Сумма элементов на пересечении строк и столбцов '
          'с нечётными индексами', odd_cross_sum),
    '3': ('Строка с максимальной суммой элементов', max_row_sum),
    '4': ('Столбец с максимальной суммой элементов', max_col_sum),
    '5': ('Сумма положительных элементов в строках, '
          'не содержащих нулей', positive_in_no_zero_rows),
}


def menu_tasks(ctx):
    """Запускает подменю обработки массива."""
    if not matrix_ready(ctx):
        return
    while True:
        print('\n--------- ФУНКЦИИ ---------')
        for num, (caption, _) in TASKS.items():
            print(f'{num}. {caption}')
        print('0. Назад')
        choice = input('Выберите функцию: ').strip()
        if choice == '0':
            return
        if choice in TASKS:
            TASKS[choice][1](ctx)
        else:
            print('Нет такого пункта, попробуйте ещё раз.')


MENU_HANDLERS = {
    '1': menu_set_dims,
    '2': menu_fill,
    '3': menu_show,
    '4': menu_tasks,
}


def main():
    """Главный цикл приложения."""
    ctx = {'dims': None, 'matrix': None}
    while True:
        print('\n------------------ МЕНЮ ------------------')
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функций')
        print('5. Выход')
        choice = input('Выберите пункт меню: ').strip()
        if choice == '5':
            print('Работа программы завершена.')
            return
        elif choice in MENU_HANDLERS:
            MENU_HANDLERS[choice](ctx)
        else:
            print('Нет такого пункта, попробуйте ещё раз.')


if __name__ == '__main__':
    main()
