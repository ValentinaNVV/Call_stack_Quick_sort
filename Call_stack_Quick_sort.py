# 01. Рекурсивная функция для вычисления n-го числа Фибрначчи
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
    
# Пример использования:
print("5-е число Фибоначчи:", fibonacci(5)) # Вывод: 5
print()

# 02. Рукурсивная функция для нахождения максимального элемента в списке, используя подход "разделяй и властвуй"
def find_max(arr, low, high):
    if low == high:
        return arr[low]
    mid = (low + high) // 2
    left_max = find_max(arr, low, mid)
    right_max = find_max(arr, mid + 1, high)
    return max(left_max, right_max)

# Пример использования:
arr = [3, 7, 2, 9, 1]
print("Исходный список:", arr)
print("Максимальный элемент:", find_max(arr, 0, len(arr) - 1)) # Вывод: 9
print()

# 03. Рекурсивная функция для сортировки списка с помощью алгоритма быстрой сортировки (Quick Sort)
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Пример использования:
arr = [3, 7, 2, 9, 1]
print("Исходный список:", arr) 
print("Отсортированный список:", quick_sort(arr)) # Вывод: [1, 2, 3, 7, 9]
print()

# Сортировка вставками
def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

import random
import timeit
# 03. Сравнение времени
sizes = [10, 100, 500]
times_quick_sort = []
times_insertion = []

for size in sizes:
    test_arr = [random.randint(1, 1000) for i in range(size)]

    t1 = timeit.timeit(lambda: quick_sort(test_arr), number=100)
    t2 = timeit.timeit(lambda: insertion_sort(test_arr), number=100)

    times_quick_sort.append(t1)
    times_insertion.append(t2)

    print(f"Размер {size}:")
    print(f"  Быстрая:     {t1:.5f} сек")
    print(f"  Вставками:  {t2:.5f} сек")
    print()