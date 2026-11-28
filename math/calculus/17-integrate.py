#!/usr/bin/env python3
"""Module that calculates the integral of a polynomial"""


def poly_integral(poly, C=0):
    """Calculates the integral of a polynomial

    poly is a list of coefficients, where the index is the power of x
    C is an integer representing the integration constant
    Returns a new list of coefficients of the integral,
    or None if poly or C are not valid
    """
    if not isinstance(poly, list) or len(poly) == 0:
        return None
    if not isinstance(C, int) or isinstance(C, bool):
        return None
    for coef in poly:
        if not isinstance(coef, (int, float)) or isinstance(coef, bool):
            return None
    result = [C]
    for i in range(len(poly)):
        coef = poly[i]
        if isinstance(coef, int) and coef % (i + 1) == 0:
            result.append(coef // (i + 1))
        else:
            value = coef / (i + 1)
            if value == int(value):
                value = int(value)
            result.append(value)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result
