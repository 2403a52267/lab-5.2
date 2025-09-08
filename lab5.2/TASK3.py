# Function to calculate the n-th Fibonacci number using recursion
def fibonacci(n):
    # The first two Fibonacci numbers are 0 and 1
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        # For n > 1, the Fibonacci number is the sum of the two preceding numbers
        return fibonacci(n-1) + fibonacci(n-2)

# Example usage:
n = 6  # You can change this value to test with other inputs
result = fibonacci(n)
print(f"The {n}-th Fibonacci number is: {result}")

# Output when n = 6:
# The 6-th Fibonacci number is: 8
