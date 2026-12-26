import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    mag = (sum([x ** 2 for x in gradient])) ** (1 / 2)
    return {
        "magnitude": mag,
        "direction": [x / mag for x in gradient] if mag != 0 else [0] * len(gradient),
        "descent_direction": [-x / mag for x in gradient]  if mag != 0 else [0] * len(gradient),
    }
