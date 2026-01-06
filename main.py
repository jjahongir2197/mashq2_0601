import math

def doira_yuzi(r):
    return math.pi * r * r

def kvadrat_yuzi(a):
    return a * a

def uchburchak_yuzi(a, h):
    return (a * h) / 2

from geometriya import *

print("Doira:", doira_yuzi(7))
print("Kvadrat:", kvadrat_yuzi(5))
print("Uchburchak:", uchburchak_yuzi(6, 4))
