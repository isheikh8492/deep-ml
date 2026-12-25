import numpy as np

def make_diagonal(x):
    # Your code here
    arr = np.zeros((x.size, x.size))
    for i in range(x.size):
        arr[i, i] = x[i]
    return arr
