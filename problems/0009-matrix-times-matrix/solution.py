import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    a = np.array(a)
    b = np.array(b)
    return (a @ b).tolist() if a.shape[1] == b.shape[0] else -1            
