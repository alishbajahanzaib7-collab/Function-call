def sum_numbers(n):
  #base case
    if n == 0:
        return 0

  # Recursive case
    return n + sum_numbers(n - 1)

# Example
result = sum_numbers(5)
print("Sum:", result)
