import random
from timeit import timeit

from sorting_algorithms import insertion_sort, merge_sort, timsort_sort


# Генеруємо випадковий список заданого розміру
def generate_random_list(size):
    return [random.randint(0, 10_000) for _ in range(size)]


# Створюємо різні типи вхідних даних для тесту
def generate_test_data(size):
    # Створюємо випадковий список
    base = generate_random_list(size)
    # Формуємо різні варіанти: випадковий, відсортований, обернений
    random_data = base
    sorted_data = sorted(base)
    reversed_data = list(reversed(sorted_data))
    return {
        "random": random_data,
        "sorted": sorted_data,
        "reversed": reversed_data,
    }


# Вимірюємо час виконання однієї функції сортування
def measure_time(sort_func, data, number=5):
    # Обгортаємо виклик у lambda, щоб timeit сам викликав сортування
    return timeit(lambda: sort_func(data), number=number)


def main():
    # Вибираємо розміри масивів для тестування
    sizes = [100, 1_000, 5_000]  # insertion_sort на 10_000 може бути дуже повільним

    algorithms = {
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort,
        "timsort_sort": timsort_sort,
    }

    # Проходимо по розмірах і типах даних
    for size in sizes:
        print(f"\n=== Розмір масиву: {size} ===")
        test_data = generate_test_data(size)

        for data_type, data in test_data.items():
            print(f"\n  Тип даних: {data_type}")
            for name, func in algorithms.items():
                # Пропускаємо insertion_sort для дуже великих розмірів, якщо треба
                if name == "insertion_sort" and size > 5_000:
                    continue

                time_spent = measure_time(func, data, number=5)
                print(f"    {name:15s}: {time_spent:.6f} сек (за 5 запусків)")


if __name__ == "__main__":
    main()
