def find_max(lst):
    if len(lst) == 1:
        return lst[0]
    mid = len(lst) // 2
    left_max = find_max(lst[:mid])
    right_max = find_max(lst[mid:])
    return left_max if left_max > right_max else right_max


if __name__ == "__main__":
    data = [3, 17, -5, 42, 9, 0, 42, -1]
    print("Список:", data)
    print("Максимум:", find_max(data))
