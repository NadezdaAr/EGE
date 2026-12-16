from itertools import product, repeat

ans = []
for pos, val in enumerate(product(sorted('БМЮРН'), repeat = 6), start = 1):
    val = ''.join(val)
    if val[0] != 'М' and val.count('Р') >= 2 and 'Ю' not in val:
        ans.append(pos)
print(max(ans))
####################
from itertools import product

ans = []
ans1 = []
for val in product('КОНЕЦ', repeat = 5):
    val = ''.join(val)
    ans.append(val)
for val1 in product('ДРАКОН', repeat = 5):
    val1 = ''.join(val1)
    ans.append(val1)
for val2 in product('КОН', repeat=5):
        val2 = ''.join(val2)
        ans1.append(val2)
print(len(set(ans)) - len(ans1))
