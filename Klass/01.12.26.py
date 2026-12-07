from itertools import product
ans = 0
for val in product('БЕРСК', repeat = 5):
    ans += 1

for val in product('БЕРСК', repeat = 6):
    ans += 1

for val in product('БЕРСК', repeat = 7):
    ans += 1

print(ans)
#################################
for i in range(5,8):
    for val in product('БЕРСК', repeat = i):
        ans += 1
################################
ans = 0
for val in product('МОЛЬ', repeat = 5):
    val = ''.join(val)
    if 'ОЬ' not in val and 'ЬЬ' not in val and val[0] != 'Ь':
        ans +=1
print(ans)
#############################
from string import printable as alph
def convert(num, sys):
    res = ''
    while num:
        res += alph[num % sys]
        num //= sys
    return res[::-1] if res else '0'

ans = []

for N in range(1, 10_000):
    R = convert(N, 9)
    if R[0] == '7':
        R = R.replace('6', '*')
        R = R.replace('3', '6')
        R = R.replace('*', '3')
        R = '34' + R
    else:
        R = '3' + R[1:] + '45'
    R = int(R, 9)
    if R < 2876:
        ans.append([R, N])
print(max(ans))
###############################
from string import printable

for x in printable[1:35]:
    num1 = int(f'6{x}QR{x}', 35)
    num2 = int(f'{x}59SH', 35)
    num3 = int(f'PH{x}69YW', 35)
    num = num1 + num2 + num3
    a = (int(max(str(num), key=lambda x: [str(num).count(x), x])))
    if num % a ** 2 == 0:
        print(num // a ** 2)
####################################
for p in range(int(max('R4T3NK4'), 36) + 1, 37):
    for s in range(int(max('BO'), 36) + 1 - 2, 35):
        num1 = int('R4', p - 1)
        num2 = int('B0', s + 2)
        num3 = int('T3NK4', p)
        if num1 + num2 + num3 == 23593399:
            print(s * p)
####################################
from itertools import product
from string import printable

ans = 0
for val in product(printable[:15], repeat = 5):
    val = ''.join(val)
    if val[0] != '0' and val.count('8') == 1:
        for i in printable[10:15]:
            val = val.replace(i, '*')
        if val.count('*') >= 2:
            ans += 1
print(ans)