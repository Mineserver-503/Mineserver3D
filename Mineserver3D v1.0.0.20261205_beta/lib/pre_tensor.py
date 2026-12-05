import math


def isten(I: any, dim: int) -> bool | None:
    if isinstance(I, (list, int, float)) == False:
        return False
    elif isinstance(I, (int, float)):
        if dim != 0:
            return False
    elif type(I) == list:
        if len(I) == 0:
            return False
        if dim == 0:
            return False
        for e in range(len(I)):
            if isten(I[e], dim - 1) == False:
                return False
            else:
                continue


def ten_size(I: list, dim: int) -> int:
    if dim == 1:
        O = len(I)
    else:
        s = [ten_size(I[e], dim - 1) for e in range(len(I))]
        O = max(s)
    return O


def zero_ten(dim: int, size: int) -> int | list:
    if dim == 0:
        return 0
    else:
        O = [zero_ten(dim - 1, size) for e in range(size)]
        return O


def ten_f(I: list, dim: int, size: int) -> list:
    I_size = ten_size(I,dim)
    comp = abs(I_size - size)
    J = [I[e1] for e1 in range(len(I))]
    if I_size <= size:
        if dim == 1:
            O = J + [0] * comp
        else:
            O1 = [ten_f(J[e2], dim - 1, size) for e2 in range(len(J))]
            O2 = [zero_ten(dim - 1, size) for e3 in range(comp)]
            O = O1 + O2
    else:
        while len(J) != size:
            J.pop()
        O = [J[e5] for e5 in range(len(J))]
        if dim != 1:
            O = [ten_f(J[e5], dim - 1, size) for e5 in range(len(J))]
    return O


def ten_p(
    I1: int | float | list, I2: int | float | list, dim: int
) -> int | float | list:
    if dim == 0:
        O = I1 + I2
    else:
        O = [ten_p(I1[e], I2[e], dim - 1) for e in range(len(I1))]
    return O


def ten_ele_sum(I: list, dim: int) -> float:
    if dim == 1:
        O = sum(I)
    else:
        O = sum([ten_ele_sum(I[e], dim - 1) for e in range(len(I))])
    return O


def sca_ten_mul(
    I1: int | float, I2: int | float | list, dim: int
) -> int | float | list:
    if dim == 0:
        O = I1 * I2
    else:
        O = [sca_ten_mul(I1, I2[e], dim - 1) for e in range(len(I2))]
    return O


def ten_isclose(
    I1: int | float | list, I2: int | float | list, dim: int
) -> bool | None:
    if dim == 0:
        if not math.isclose(I1, I2):
            return False
    else:
        for e in range(len(I1)):
            if ten_isclose(I1[e], I2[e], dim - 1) == False:
                return False
