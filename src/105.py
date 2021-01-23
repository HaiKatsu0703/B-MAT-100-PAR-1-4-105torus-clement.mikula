#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 105torus
## File description:
## 105torus
##

from src.function import *
from src.bisection import *
from src.newton import *
from src.secant import *
import math
import sys

class params:
    a0 = 0
    a1 = 0
    a2 = 0
    a3 = 0
    a4 = 0

def main(argv):
    if len(argv) != 8:
        print("Wrong number of arguments")
        sys.exit(84)
    if (argv[1] != '1' and argv[1] != '2' and argv[1] != '3'):
        print("Wrong argument")
        sys.exit(84)
    params.a0 = int(argv[2])
    params.a1 = int(argv[3])
    params.a2 = int(argv[4])
    params.a3 = int(argv[5])
    params.a4 = int(argv[6])
    if (argv[1] == '1'):
        bisection(int(argv[7]), params)
    if (argv[1] == '2'):
        newton(int(argv[7]), params)
    if (argv[1] == '3'):
        secant(int(argv[7]), params)
    return 0

if (__name__ == "__main__"):
    main(sys.argv)
