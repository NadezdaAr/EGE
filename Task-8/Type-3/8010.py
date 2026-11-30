from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:9], repeat = 7):
    val = ''.join(val)
    if val[0] != '0' and val.count('8') == '1':
        if val[0] not in alph[1:9:2] and val[-1] not in alph[0:9:2]:
            ans += 1
print(ans)