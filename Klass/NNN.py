ans = []

for N in range(1, 10_000):
    R = f'{N:b}'
    if R.count('1') % 2 == 0:
        R = '10' + R[2:] + '0'
    else:
        R = '11' + R[2:] + '1'
    R = int(R, 2)
    if R <= 19:
        ans.append(N)

print(max(ans))
#############################3
num = 3 * 3125**8 + 2 * 625**7 - 4 * 625**6 + 3 * 125**5 - 2 * 25**4 - 2025
cnt = 0
while num:
    if num % 25 == 0: cnt += 1
    num //= 25

print(cnt)
############################
from string import printable as alph

for x in alph[1:22]:
    num1 = int(f'12313{x}57', 22)
    num2 = int(f'1{x}34561', 22)
    num = num1 + num2
    if num % 21 == 0:
        print(num // 21)
##################################
def convert(num, sys):
    res = ''
    while num:
        res += num % sys
        num //= sys
    return res[::-1] if res else '0'

ans = []

if N in range(1, 10_000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = '1' + R + '02'
    else:
        M = (N % 3) * 5
        R = R + str(convert(M, 3))
    R = int(R, 3)
    if R >= 177:
        ans.append(N)

print(min(ans))