def solve_linear(a, b):
    """
    Solves the linear equation: ax + b = 0
    Returns a descriptive result string after solving.
    """
    
    # Handle Special Cases
    if a == 0:
        if b == 0:
            return "Infinite solutions (identity equation)."
        return "No solution (Inconsistent equation)."
    
    # Compute Solution
    x = -b / a
    
    # Format (Avoid unnecessary decimals like 2.0)
    if x.is_integer():
        x = int(x)
    
    return f"Unique solution: x = {x}"

# Starter Code (Starter code given with the project)
while True:
    try:
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        break
    except ValueError:
        print("Incorrect input. Please enter numeric values only.\n")

print("\nResult:")
print(solve_linear(a, b))