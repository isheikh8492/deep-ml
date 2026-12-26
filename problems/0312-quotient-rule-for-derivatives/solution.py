import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    u = g_coeffs
    v = h_coeffs

    dudx = [u[len(u) - 1 - e] * e for e in range(len(u) - 1, 0, -1)]
    dvdx = [v[len(v) - 1 - e] * e for e in range(len(v) - 1, 0, -1)]

    def evaluate_poly(coeffs, x):
        deg = len(coeffs) - 1
        return sum(c * (x ** (deg - i)) for i, c in enumerate(coeffs))
    
    u_val = evaluate_poly(u, x)
    v_val = evaluate_poly(v, x)
    dudx_val = evaluate_poly(dudx, x) if dudx else 0.0
    dvdx_val = evaluate_poly(dvdx, x) if dvdx else 0.0
    
    return (dudx_val * v_val - u_val * dvdx_val) / (v_val ** 2)