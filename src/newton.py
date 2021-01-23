##
## EPITECH PROJECT, 2020
## newton
## File description:
## newton
##

from src.function import *

def newton(n, params):
    xn = 0.5
    print("x =", xn)
    while abs(function(xn, params)) >= 10 ** (-n):
        xn = xn - (function(xn, params) / prime_function(xn, params))
        tangent = (xn, function(xn, params))
        if len(str(xn)) > 12:
            print("x = %.12f" % xn)
        else:
            print("x =", xn)
    return xn