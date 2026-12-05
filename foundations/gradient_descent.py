class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: float) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        x_old = init
        for itr in range(iterations):
            diff_f_x = 2 * x_old
            x_new = x_old - learning_rate * diff_f_x
            x_old = x_new
            

        return round(x_old,5)
            
