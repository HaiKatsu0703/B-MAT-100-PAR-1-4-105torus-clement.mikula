##
## EPITECH PROJECT, 2020
## secant
## File description:
## secant
##

from src.function import *

def secant(n, params):
    x0 = 0
    x1 = 1
    xn = 0
    while abs(function(xn, params)) > 10 ** (-n):
        if ((function(x1, params) - function(x0, params)) < 0):
            sys.exit(84)
        xn = x1 - ((function(x1, params) * (x1 - x0)) / (function(x1, params) - function(x0, params)))
        secant_point1 = (x0, function(x0, params))
        secant_point2 = (x1, function(x1, params))
        x0 = x1
        x1 = xn
        if len(str(xn)) > 8:
            print("x = %.8f" % xn)
        else:
            print("x =", xn)
    return xn