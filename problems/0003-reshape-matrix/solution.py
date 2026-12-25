import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    arr = np.array(a)
    rows, cols = new_shape
    return arr.reshape(new_shape).tolist() if arr.size == rows * cols else []