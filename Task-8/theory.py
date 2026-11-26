from itertools import *

# Формирует все возможные комбинации с повторением
for val in product('ФОКУС', repeat=5):
    val = ''.join(val)

for pos, val in enumerate(product('ФОКУС', repeat=5)):
    val = ''.join(val)