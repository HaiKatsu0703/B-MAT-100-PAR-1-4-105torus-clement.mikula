#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 105torus
## File description:
## 105torus
##

import math
import sys

class params:
    a0 = 0
    a1 = 0
    a2 = 0
    a3 = 0
    a4 = 0

def function(x):
    res1 = params.a4 * (x ** 4)
    res2 = params.a3 * (x ** 3)
    res3 = params.a2 * (x ** 2)
    res4 = params.a1 * (x ** 1)
    res = res1 + res2 + res3 + res4 + params.a0
    #print(res)
    return res

def prime_function(x):
    res1 = 4 * (params.a4 * (x ** 3))
    res2 = 3 * (params.a3 * (x ** 2))
    res3 = 2 * (params.a2 * (x ** 1))
    res = res1 + res2 + res3 + params.a1
    #print(res)
    return res

def bisection(n):
    interval = [0, 1]
    c = (interval[0] + interval[1]) / 2
    while abs(function(c)) > 10 ** (-n):
        c = (interval[0] + interval[1]) / 2
        if (function(interval[0]) * function(c)) < 0:
            interval[1] = c
        else:
            interval[0] = c
        print("x = ", c)

def newton(n):
    xn = 0.5
    print("x =", xn)
    while abs(function(xn)) >= 10 ** (-n):
        xn = xn - (function(xn) / prime_function(xn))
        tangent = (xn, function(xn))
        print("x = %.12f" % xn)

#function(5)
#prime_function(5)
#bisection(6)
#newton(12)

def main(argv):
    if len(argv) != 8:
        print("Wrong number of arguments")
        return 84
    if (argv[1] != '1' and argv[1] != '2' and argv[1] != '3'):
        print("Wrong argument")
    params.a0 = int(argv[2])
    params.a1 = int(argv[3])
    params.a2 = int(argv[4])
    params.a3 = int(argv[5])
    params.a4 = int(argv[6])
    if (argv[1] == '1'):
        bisection(int(argv[7]))
    if (argv[1] == '2'):
        newton(int(argv[7]))
    return 0

if (__name__ == "__main__"):
    main(sys.argv)