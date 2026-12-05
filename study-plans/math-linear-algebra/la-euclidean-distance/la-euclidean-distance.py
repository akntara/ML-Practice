import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a float.
    """
    x_array=np.array(x,dtype=np.float64)
    y_arraay=np.array(y,dtype=np.float64)
    diff=x_array - y_arraay
    return float(np.sqrt(np.sum(diff**2)))