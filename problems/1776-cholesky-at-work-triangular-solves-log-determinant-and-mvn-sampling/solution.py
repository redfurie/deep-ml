import numpy as np

def forward_sub(L, b):
    m = L.shape[0]

    y = np.zeros(m)
    for i in range(m):
        sum = np.dot(L[i,:i],y[:i])
        y[i] = (b[i] - sum)/L[i,i]
    
    return y

def back_sub(U, y):
    m = U.shape[0]

    x = np.zeros(m)
    for i in range(m - 1, -1, -1):
        sum = np.dot(U[i,i+1:],x[i+1:])
        x[i] = (y[i] - sum)/U[i,i]
    
    return x

def chol_solve(A, b):
    L = np.linalg.cholesky(A)

    y = forward_sub(L,b)

    x = back_sub(L.T,y) 

    return x

def logdet_chol(A):
    L = np.linalg.cholesky(A)
    return 2.0 * np.sum(np.log(np.diag(L)))

def mvn_sample(mu, Sigma, eps):
    L = np.linalg.cholesky(Sigma)
    return eps @ L.T + mu
