from itertools import product
ans = 0
for pos, val in enumerate(product(sorted('ЦВЕТОК'), repeat=6), start = 1):
    val = ''.join(val)
    if val.count('В') == 0 and val.count('К') == 0 and val.count('Е') == 0 and val.count('Т') == 2 and val.count('Ц') == 1 and pos % 2 != 0:
            ans+=1
print(ans)
####################################
from itertools import product
from string import printable as alph
cnt = 0
for val in product(alph[:7], repeat = 7):
    val = ''.join(val)
    if val[0] != '0':
        for i in alph[:7:2]:
            val = val.replace(i, '*')
        if val.count('*') == 2:
            cnt += 1
print(cnt)
##################################
ans = []
for N in range(1, 10_000):
    R = f'{N:b}'
    if N % 2 == 0:
        R = '10' + R
    else:
        R = '1' + R + '01'
    R = int(R, 2)
    if N in (4, 5):
        print(R)
    if R >= 190:
        ans.append(N)

print(min(ans))
###################################
num = 2 * 729**1021 - 2 * 243*1022 + 81**1023 - 2*27**1024 - 1025
cnt = 0