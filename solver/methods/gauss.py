def gauss(A, b):
    n = len(A)

    M = [A[i][:] + [b[i]] for i in range(n)]

    for a in range(n):
        p = max(range(a, n), key=lambda i: abs(M[i][a]))
        if abs(M[p][a]) < 1e-12:
            raise ValueError
        M[a], M[p] = M[p], M[a]

        for i in range(a + 1, n):
            f = M[i][a] / M[a][a]
            for j in range(a, n + 1):
                M[i][j] -= f * M[a][j]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][n] - s) / M[i][i]
    return x
