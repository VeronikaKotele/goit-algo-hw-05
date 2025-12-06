import random

def binary_search_float(arr: list[float], value: float) -> tuple[int, float|None]:
    '''
    Двійковий пошук для відсортованого масиву з дробовими числами повертає кортеж (i, upper_bound), де 
     i = кількість ітерацій, потрібних для знаходження елемента,
     upper_bound - верхня межа — це найменший елемент, який є >= заданому значенню.
    '''
    left = 0
    right = len(arr) - 1
    iterations = 0
    while left < right:
        iterations += 1
        mid = (left + right) // 2
        if arr[mid] < value:
            left = mid + 1
        elif arr[mid] > value:
            right = mid - 1
        else:
            return (iterations, arr[mid])

    #right == left:
    if arr[right] < value:
        right += 1

    if right >= len(arr):
        return (iterations, None)

    return (iterations, arr[right])

# Тестуємо нашу функцію двійкового пошуку:
arr = [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7, 8.8, 9.9]
value = 5.0
print(f"Верхня межа для {value} в масиві {arr}: {binary_search_float(arr, value)}")  # Виведе: (4, 5.5)

arr2 = []
for _ in range(10):
    arr2.append(round(random.uniform(0.0, 100.0), 2))
arr2.sort()
value2 = 50.0
print(f"Верхня межа для {value2} в масиві {arr2}: {binary_search_float(arr2, value2)}")  # Виведе щось на кшталт: (1-5,  5X.XX)

value3 = 0.0
print(f"Верхня межа для {value3} в масиві {arr2}: {binary_search_float(arr2, value3)}")  # Виведе щось на кшталт: (1-5,  X.XX)

value4 = 100.0
print(f"Верхня межа для {value4} в масиві {arr2}: {binary_search_float(arr2, value4)}")  # Виведе щось на кшталт: (1-5,  None)