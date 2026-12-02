import random


def quicksort(lst):
    if len(lst) <= 1:
        return lst
    pivot = lst[len(lst) // 2]
    less = [x for x in lst if x < pivot]
    equal = [x for x in lst if x == pivot]
    greater = [x for x in lst if x > pivot]
    return quicksort(less) + equal + quicksort(greater)


def quicksort_inplace(lst, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low < high:
        p = partition(lst, low, high)
        quicksort_inplace(lst, low, p)
        quicksort_inplace(lst, p + 1, high)
    return lst


def partition(lst, low, high):
    pivot = lst[(low + high) // 2]
    i, j = low - 1, high + 1
    while True:
        i += 1
        while lst[i] < pivot:
            i += 1
        j -= 1
        while lst[j] > pivot:
            j -= 1
        if i >= j:
            return j
        lst[i], lst[j] = lst[j], lst[i]


if __name__ == "__main__":
    sample = [10, 7, 8, 9, 1, 5, 3, 42, 0, 7]
    print("Исходный список:", sample)
    print("quicksort():        ", quicksort(sample))
    print("quicksort_inplace():", quicksort_inplace(sample.copy()))

    big = [random.randint(-1000, 1000) for _ in range(1000)]
    assert quicksort(big) == sorted(big)
    assert quicksort_inplace(big.copy()) == sorted(big)
    print("Проверка на 1000 случайных элементов: OK")
