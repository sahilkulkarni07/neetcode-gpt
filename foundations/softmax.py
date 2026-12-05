import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)
        ans  = []
        maxi = max(z)
        su = 0
        for i in z:
            su += math.e**(i-maxi)
        for i in z:
            z_1 = i - maxi
            ans.append(np.round(math.e**(z_1)/su,4))

        return ans

