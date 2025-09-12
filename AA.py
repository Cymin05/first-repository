import random

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

arr = [random.randint(1, 100) for _ in range(10)]
print("정렬 전:", arr)
sorted_arr = bubble_sort(arr)
print("정렬 후:", sorted_arr)
