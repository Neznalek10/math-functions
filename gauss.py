import tkinter as tk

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


def formatting(user_k):
    data = {
        "coeficients" : [],
        "vars" : [],
        "results" : []
    }


    for n, elem in enumerate(user_k.split(";")):
        data["coeficients"].append([0.0] * len(data["vars"]))

        left, right = elem.split("=")
        data["results"].append(float(right.replace(" ", "").replace(",", ".")))

        sign = 1
        for token in left.split():
            if token == "-":
                sign = -1
                continue
            if token == "+":
                sign = 1
                continue

            num = []
            char = []
            for value in token:
                if value == "-":
                    sign *= -1
                if value.isdigit() or value == '.':
                    num.append(value)
                elif value.isalpha():
                    char.append(value)

            coef = sign * float("".join(num) if num else 1.0)
            sign = 1
            name = "".join(char)

            if name == '':
                data["results"][n] -= coef
                continue

            if name not in data["vars"]:
                data["vars"].append(name)
                for row in data["coeficients"]:
                    row.append(0.0)
            
            data["coeficients"][n][data["vars"].index(name)] += coef
    return data


us = input("Write all functions, each one of them separate with comma and on right side of the equal sign there has to be a number only!!! \n Avoid using useless signs!: ")

structure = formatting(us)
print(gauss(structure["coeficients"], structure["results"]))


