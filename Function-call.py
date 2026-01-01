def print_numbers(n):
    if n == 0:
        return
    # Recursive call
    print_numbers(n - 1)
    # Print after recursion
    print(n)

print_numbers(5)
