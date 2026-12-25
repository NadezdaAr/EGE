from itertools import combinations

def f(x):
    P = 10 <= x <= 45
    Q = 35 <= x <= 78
    A = A1 <= x <= A2
    return ((not P) <= Q) and not A

line_A = sorted([10, 45, 35, 78])
line_x = [x + .1 for x in line_A]

ans = []
for A1, A2 in combinations(line_A, 2):
    if all(not f(x) for x in line_x):
        ans.append(A2-A1)
print(min(ans))