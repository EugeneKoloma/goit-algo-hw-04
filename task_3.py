import random
from timeit import timeit

def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j]:
            lst[j+1] = lst[j]
            j -= 1
        lst[j+1] = key
    return lst

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index, right_index = 0, 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged

if __name__ == '__main__':
    arr100 = random.sample(range(100), 100)
    arr1000 = random.sample(range(1000), 1000)
    arr10000 = random.sample(range(10000), 10000)
    arr100000 = random.sample(range(100000), 100000)

    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Python sorted()": sorted
    }

    # --- Вивід заголовку ---
    print(f"{'Algorithm':<20} {'100 elems':<15} {'1k elems':<15} {'10k elems':<15} {'100k elems':<15}")
    print("-" * 80)

    # --- Вивід результатів ---
    for name, func in algorithms.items():
        t100 = timeit(lambda: func(arr100), number=1)
        t10000 = timeit(lambda: func(arr1000), number=1)
        t100000 = timeit(lambda: func(arr10000), number=1)
        t1000000 = timeit(lambda: func(arr100000), number=1)
        print(f"{name:<20} {t100:<15.6f} {t10000:<15.6f} {t100000:<15.6f} {t1000000:<15.6f}")

# Results in seconds:
# Algorithm            100 elems       1k elems        10k elems       100k elems
# --------------------------------------------------------------------------------
# Insertion Sort       0.000084        0.010580        1.179297        117.016949
# Merge Sort           0.000070        0.000608        0.007450        0.086831
# Python sorted()      0.000003        0.000009        0.000047        0.000363