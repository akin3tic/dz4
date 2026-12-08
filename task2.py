def count_numbers(data):
    if len(data) == 0:
        return 0
    else: 
        if isinstance(data[0], int):
            return 1 + count_numbers(data[1:])
        elif isinstance(data[0], list):
            return count_numbers(data[0]) + count_numbers(data[1:])
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))