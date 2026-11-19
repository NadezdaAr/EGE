from string import printable as alph

def convert(num, sys):
    res = ''
    while num:
        res = alph[num % sys]
        num //= sys
    return res[::-1] if res else '0'

#1##################################################
num = 2 * 2187**567 + 729**566 - 2 * 243**565 + 81**564 - 2 * 27**563 - 6561
cnt = 0
while num:
    R = num % 27
    cnt += R % 2 == 0 and R > 9
    num //= 27
print(cnt)
#2###################################################
for x in range(0, 22):
    num1 = int(f'27{alph[x]}98966', 22)
    num2 = int(f'26{alph[x]}33', 22)
    num3 = int(f'522{alph[x]}5', 22)
    num = num1 + num2 + num3
    if num % 21 == 0:
        print(num // 21, x)
#3###################################################
ans = []
for x in range(1, 3001):
    num = 9 * 11 ** 210 + 8 * 11 ** 150 - x
    cnt = 0
    while num:
       if num % 11 == 0: cnt += 1
       num //= 11
    if cnt == 60:
        ans.append(x)
print(max(ans))
#4###################################################
ans = []
for x in range(1, 2031):
    num = 2**2025 + 2**2024 - 2**2021 - x
    cnt = 0
    while num:
       if num % 4 == 0: cnt += 1
       num //= 4
    ans.append([cnt, x])
print(max(ans))
#5#####################################################
ans = []
for x in range(1, 2031):
    num = 3**100 - x
    cnt = 0
    while num:
       if num % 3 == 0: cnt += 1
       num //= 3
    ans.append([cnt, x])
print(max(ans))
#6###################################################
student = [('Анна', 16), ('Бронислав', 15), ('Федот', 18)]
old = max(student, key = lambda x: x[1] )
print(old[0])
#7##################################################
student = [(19, 172, 94, "Анатолий"), (18, 181, 69, "Бронислав"), (19, 164, 128, "Вавилен"), (18, 175, 67, "Геннадий")]
result = sorted(student, key=lambda x: x[2] / x[1] ** 2)

