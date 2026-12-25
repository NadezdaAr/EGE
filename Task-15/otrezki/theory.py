from itertools import combinations

def f(x):
    P = 12 <= x <= 26
    Q = 30 <= x <= 53
    A = A1 <= x <= A2
    return (A <= P) or Q

# Ручная сортировка
line_A = [12, 26, 30, 53]
line_x = [12.1, 26.1, 30.1]

# Автоматическая сортировка
line_A = sorted([12, 30, 26, 53])
line_x = [i + .1 for i in line_A]

ans = []
for A1, A2 in combinations(line_A, 2):
    # Если просят истину
    if all(f(x) for x in line_x):
        ans.append(A2 - A1)

    # Если просят ложь
    if all(not f(x) for x in line_x):
        ans.append(A2 - A1)
print(max(ans))