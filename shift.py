def move_zeros(numbers):
    non_zeros = [num for num in numbers if num != 0]
    zeros = [0] * (len(numbers) - len(non_zeros))
    return non_zeros + zeros

# Example:
print(move_zeros([0, 1, 0, 3, 12]))  # Output: [1, 3, 12, 0, 0]
