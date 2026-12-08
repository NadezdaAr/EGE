from itertools import permutations

graph = 'АБ БВ ВЖ ЖГ ГД ДЕ ЕБ ЖБ ЖЕ ЖД'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

print(*range(1, 10))
for line in permutations('АБВГДЕЖ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
#######################################
from itertools import permutations

graph = 'АБ БГ ГЕ ЕЗ ЗД ДВ ВБ ГД АВ'.split()
matrix = '67 567 456 35 234 123 12'.split()

print(*range(1, 7))
for line in permutations('АБВГДЕЗ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)