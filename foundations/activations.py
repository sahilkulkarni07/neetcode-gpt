import numpy as np
from numpy.typing import NDArray
import math

class Solution:
    
    def sigmoid(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array
        # Formula: 1 / (1 + e^(-z))
        # return np.round(your_answer, 5)
        Fin  = []
        for i in z:
            sig = 1 / (1 + math.e ** (-i))
            Fin.append(round(sig,5))

        return Fin

    def relu(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array
        # Formula: max(0, z) element-wise
        Fin  = []
        for i in z:
            relu = max(0,i)
            Fin.append(round(float(relu),5))

        return Fin
