##
## EPITECH PROJECT, 2020
## bisection
## File description:
## bisection
##

from src.function import *

def bisection(n, params):
    interval = [0, 1]
    c = (interval[0] + interval[1]) / 2
    while abs(function(c, params)) > 10 ** (-n):
        c = (interval[0] + interval[1]) / 2
        if (function(interval[0], params) * function(c, params)) < 0:
            interval[1] = c
        else:
            interval[0] = c
        if len(str(c)) > 7:
            print("x = %.6f" % c)
        else:
            print("x =", c)
    return c