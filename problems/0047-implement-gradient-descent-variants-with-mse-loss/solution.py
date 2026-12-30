import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    X = np.asarray(X)
    y = np.asarray(y)

    m, n = X.shape

    method = method.lower()
    if method == 'batch':
        step = m
    elif method == 'stochastic':
        step = 1
    elif method == 'mini_batch' :
        step = batch_size
    else:
        raise ValueError(f"Unsupported method: {method} \nPlease enter a valid method.")
    
    w = np.zeros(n, dtype=float)
    for _ in range(n_epochs):
        for start in range(0, m, step):
            end = min(start + step, m)
            X_b = X[start:end]
            y_b = y[start:end]
            k = len(y_b)

            g = (2.0/k) * (X_b.T @ (X_b @ w - y_b))
            w -= learning_rate * g

        mse = float(np.mean((X @ w - y)**2))
    return w