from math import *

for N in range(1, 10_000):
    i = ceil(log2(N))
    V = 1280*720*i*69
    if V > 270*245760:
        print(N)