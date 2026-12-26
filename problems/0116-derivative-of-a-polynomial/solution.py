def poly_term_derivative(c: float, x: float, n: float) -> float:
    # Your code here
    c *= n
    n -= 1
    return c * (x ** n) 