def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0

def proof_even_sum(a: int, b: int) -> None:
    """Demonstrate that the sum of two even numbers is even."""
    if is_even(a) and is_even(b):
        result = a + b
        print(f"{a} + {b} = {result}, which is even.")
    else:
        print("Both numbers must be even for this proof.")

# Test cases
proof_even_sum(2, 4)
proof_even_sum(10, 22)
proof_even_sum(3, 6)  # This one fails the condition
