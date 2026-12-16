import numpy as np

def reshape_array(data: list, operation: str) -> np.ndarray:
    """
    Returns a float64 array with the shape selected by operation.
    """
    l=np.array(data,dtype=np.float64)
    l1=l.T
    if operation == 'flatten':
        return np.ravel(l)
    elif operation == 'transpose':
         return l1
    else:
        return np.expand_dims(l,axis=0)
