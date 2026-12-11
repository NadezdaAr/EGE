from itertools import permutations

graph = 'AE EH HG GC CF FA ED DF DB BH BG'.split()
matrix = '367 568 18 58 247 127 156 234'.split()

print(*range(1, 11))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
#################################################
from itertools import permutations

graph = 'HF FE ED DG GA AH HB BF BC CG'.split()
matrix = '478 38 256 15 34 37 168 127'.split()
print(*range(1, 10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
##################################################
from itertools import permutations

graph = 'BD DG GA AF FH HC CB BE ED EH GF'.split()
matrix = '234 157 147 138 268 58 23 456'.split()

print(*range(1, 11))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)
#################################################
from itertools import permutations

graph = 'CH HA AD DF FB BC HE EA EB GF GD'.split()
matrix = '567 38 248 367 168 145 14 235'.split()

print(*range(1, 11))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j, in graph):
        print(*line)