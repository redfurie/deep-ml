import numpy as np

def qr_decomposition(A: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    """
    Perform QR decomposition using Gram-Schmidt process.
    
    Args:
        A: An m x n matrix represented as list of lists
    
    Returns:
        Tuple of (Q, R) where Q is orthogonal and R is upper triangular
    """
    A = np.array(A)

    m,n = np.shape(A)

    Q = np.zeros((m,n))
    for i,col in  enumerate(A.T):
        Q[:,i] = col
        for pre_vec in Q.T[:i]:
            Q[:,i] -= (pre_vec @ col) / (pre_vec @ pre_vec) * pre_vec
    Q /= np.linalg.norm(Q,axis=0)
    R = Q.T @ A
    return Q,R