import numpy as np
from numpy.typing import NDArray


class Solution:

    def binary_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: true labels (0 or 1)
        # y_pred: predicted probabilities
        # Hint: add a small epsilon (1e-7) to y_pred to avoid log(0)
        # return round(your_answer, 4)
        ans = []
        for i in range(len(y_true)):
            ans.append(-(y_true[i] * math.log(y_pred[i]) + (1-y_true[i])* math.log(1-y_pred[i])))

        return round((sum(ans)/len(y_true)),4)

    def categorical_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: one-hot encoded true labels (shape: n_samples x n_classes)
        # y_pred: predicted probabilities (shape: n_samples x n_classes)
        # Hint: add a small epsilon (1e-7) to y_pred to avoid log(0)
        # return round(your_answer, 4)
        ans = []
        for i in range(len(y_true)):
            for j in range(len(y_true[i])):
                ans.append(-(y_true[i][j] * np.log(y_pred[i][j]+1e-7)))

        return round((sum(ans)/len(y_true)),4)
        import math

    # def categorical_cross_entropy(self, y_true: list[-1], y_pred: list[-1]) -> float:
    #     total_loss = 0.0
    #     n_samples = len(y_true)
        
    #     for i in range(n_samples):
    #         for j in range(len(y_true[i])):
    #             total_loss += y_true[i][j] * math.log(y_pred[i][j] + 1e-7)
                
    #     # Divide total loss by the number of samples (rows)
    #     return round(-(total_loss / n_samples), 4)
