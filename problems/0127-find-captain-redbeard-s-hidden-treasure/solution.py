def find_treasure(start_x: float) -> float:
    """
    Find the x-coordinate where f(x) = x^4 - 3x^3 + 2 is minimized.

  Returns:
        float: The x-coordinate of the minimum point.
    """
    # Your code here
    def f(x):
        return x**4 - 3 * x**3 + 2

    def dfdx(x):
        return 4 * x**3 - 9 * x**2

    max_iters = 5000
    lr = 0.01
    tolerance = 1e-4

    x = start_x
    candidates = []

    for _ in range(max_iters):
        gradient = dfdx(x)

        if abs(gradient) < tolerance:
            candidates.append(x)

            if abs(x) < 0.01:
                x += 0.1
            else:
                break
        else:
            x -= lr * gradient

    if not candidates:
        return x

    return min(candidates, key=f)





      
      
