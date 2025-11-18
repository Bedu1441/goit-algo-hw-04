import heapq


def merge_k_lists(lists):
    # Створюємо порожню мін-купу
    heap = []
    result = []

    # Ініціалізуємо купу першими елементами кожного списку
    # Додаємо кортежі (значення, індекс_списку, індекс_елемента)
    for list_idx, lst in enumerate(lists):
        if lst:  # Перевіряємо, що список не порожній
            heapq.heappush(heap, (lst[0], list_idx, 0))

    # Поки у купі є елементи — дістаємо мінімальний та додаємо в результат
    while heap:
        value, list_idx, elem_idx = heapq.heappop(heap)
        result.append(value)

        # Переходимо до наступного елемента у цьому ж списку
        next_idx = elem_idx + 1
        if next_idx < len(lists[list_idx]):
            next_value = lists[list_idx][next_idx]
            heapq.heappush(heap, (next_value, list_idx, next_idx))

    return result


if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
