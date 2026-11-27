def find_lowest(numbers):
    if not numbers:
        return None
    lowest = numbers[0]
    for num in numbers:
        if num < lowest:
            lowest = num
    return lowest

print(find_lowest([10, 4, 2, 8, -3, 7]))
