##
## EPITECH PROJECT, 2020
## function
## File description:
## function
##

def function(x, params):
    res1 = params.a4 * (x ** 4)
    res2 = params.a3 * (x ** 3)
    res3 = params.a2 * (x ** 2)
    res4 = params.a1 * (x ** 1)
    res = res1 + res2 + res3 + res4 + params.a0
    return res

def prime_function(x, params):
    res1 = 4 * (params.a4 * (x ** 3))
    res2 = 3 * (params.a3 * (x ** 2))
    res3 = 2 * (params.a2 * (x ** 1))
    res = res1 + res2 + res3 + params.a1
    return res