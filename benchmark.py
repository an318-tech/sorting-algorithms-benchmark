import random
import timeit
import sys
sys.setrecursionlimit(100000)

from quicksort import quicksort, quicksort_inplace


def insertion_sort(lst):
    result = lst.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def quicksort_worst(lst, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low < high:
        pivot = lst[low]
        i = high + 1
        for j in range(high, low - 1, -1):
            if lst[j] > pivot:
                i -= 1
                lst[i], lst[j] = lst[j], lst[i]
        lst[i - 1], lst[low] = lst[low], lst[i - 1]
        p = i - 1
        quicksort_worst(lst, low, p - 1)
        quicksort_worst(lst, p + 1, high)
    return lst


def measure(func, data, repeats=5):
    timer = timeit.Timer(lambda: func(data.copy()))
    return min(timer.repeat(repeats, 1))


def run():
    sizes = [10, 100, 1000, 5000]
    data_sets = {
        "случайный": lambda n: [random.randint(-10**6, 10**6) for _ in range(n)],
        "отсортированный": lambda n: list(range(n)),
        "обратный порядок": lambda n: list(range(n, 0, -1)),
    }
    for title, gen in data_sets.items():
        print(f"--- Данные: {title} ---")
        print(f"{'N':>6} | {'QuickSort, мс':>14} | {'Вставками, мс':>14} | {'Ускорение':>10}")
        print("-" * 55)
        for n in sizes:
            data = gen(n)
            t_q = measure(quicksort, data)
            t_i = measure(insertion_sort, data)
            print(f"{n:>6} | {t_q*1000:>14.3f} | {t_i*1000:>14.3f} | {t_i/t_q:>9.1f}x")
        print()

    print("--- Худший случай для QuickSort (опорный — первый элемент, отсортированные данные) ---")
    print(f"{'N':>6} | {'QuickSort (первый опорный), мс':>30} | {'QuickSort (средний), мс':>24}")
    print("-" * 70)
    for n in [100, 500, 1000, 2000]:
        data = list(range(n))
        t_w = measure(quicksort_worst, data)
        t_m = measure(quicksort_inplace, data)
        print(f"{n:>6} | {t_w*1000:>30.3f} | {t_m*1000:>24.3f}")


if __name__ == "__main__":
    run()
