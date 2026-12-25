from itertools import combinations

def f(x):
    P = 15 <= x <= 33
    Q = 35 <= x <= 48
    A = A1 <= x <= A2
    return (A and (not Q)) <= (P or Q)

line_A = sorted([15, 33, 35, 48])
line_x = [x + .1 for x in line_A]

ans = []
for A1, A2 in combinations(line_A, 2):
    if all(f(x) for x in line_x):
        ans.append(A2 - A1)
print(max(ans))