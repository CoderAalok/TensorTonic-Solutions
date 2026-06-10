import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Write code here
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)

    # no. of training examples
    m  = y_true.shape[0]
    # calculate error
    error = (y_pred - y_true)
    # calculate MSE
    loss = (1 / m) * np.sum(error**2)

    return loss
