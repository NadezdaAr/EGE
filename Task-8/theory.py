from itertools import *
# Буквы в алфавитном порядке
alph = sorted("АВЛОР")
# Буквы в обратном алфовитном порядке
alph = sorted("АВЛОР", reverse=True)

# Формирует все возможные комбинации с повторением
for val in product('ФОКУС', repeat=5):
    val = ''.join(val)

for pos, val in enumerate(product('ФОКУС', repeat=5)):
    val = ''.join(val)

# Формирует все возможные перестановки
print(*permutations('12'))
    val = ''.join(val)