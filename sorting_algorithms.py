# Реалізуємо сортування вставками
def insertion_sort(arr):
    # Робимо копію, щоб не змінювати вихідний список
    a = arr.copy()
    # Проходимо по елементах з індексу 1
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        # Зсуваємо більші елементи вправо
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        # Вставляємо ключ на потрібну позицію
        a[j + 1] = key
    return a


# Допоміжна функція злиття двох відсортованих списків
def _merge(left, right):
    result = []
    i = 0
    j = 0

    # Зливаємо поки в обох списках є елементи
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Додаємо залишки з лівого і правого списку
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# Реалізуємо сортування злиттям
def merge_sort(arr):
    # Завершуємо рекурсію для списків довжини 0 або 1
    if len(arr) <= 1:
        return arr.copy()

    # Ділимо список навпіл
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Повертаємо результат злиття
    return _merge(left, right)


# Обгортаємо вбудований Timsort
def timsort_sort(arr):
    # Використовуємо вбудований sorted (Timsort)
    return sorted(arr)
