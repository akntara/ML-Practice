import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    total=0.0
    prod=1.0
    for xi ,yi in zip(x,y):
        prod=(xi*yi)
        total=total+prod

    return total