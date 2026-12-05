import math

import lib.tensor as tensor


def isqua(I: any) -> bool:
    if not tensor.isten(I, 1):
        return False
    if not (len(I) == 4):
        return False
    return True


def qua_mod(I: list) -> float:
    TE1 = f"{qua_mod.__name__}: Incorrect type of I"
    if not isqua(I):
        raise TE1
    return tensor.vec_mod(I)


def qua_unit(I: list) -> list:
    # Extra Condition : qua_mod(I) != 0
    TE1 = f"{qua_unit.__name__}: Incorrect type of I"
    VE1 = f"{qua_unit.__name__}: Incorrect value of qua_mod(I)"
    if not isqua(I):
        raise TypeError(TE1)
    if qua_mod(I) == 0:
        raise ValueError(VE1)
    return tensor.vec_unit(I)


def qua_arg(I: list) -> float:
    # Extra Condition : qua_mod(I) != 0
    TE1 = f"{qua_arg.__name__}: Incorrect type of I"
    VE1 = f"{qua_arg.__name__}: Incorrect value of qua_mod(I)"
    if not isqua(I):
        raise TypeError(TE1)
    if qua_mod(I) == 0:
        raise ValueError(VE1)
    J = qua_unit(I)
    return tensor.sca_acos(J[0])


def qua_conj(I: list) -> list:
    TE1 = f"{qua_conj.__name__}: Incorrect type of I"
    if not isqua(I):
        raise TypeError(TE1)
    O = [I[0], -I[1], -I[2], -I[3]]
    return O


def qua_p(I1: list, I2: list) -> list:
    TE1 = f"{qua_p.__name__}: Incorrect type of I1"
    TE2 = f"{qua_p.__name__}: Incorrect type of I2"
    if not isqua(I1):
        raise TypeError(TE1)
    if not isqua(I2):
        return TypeError(TE2)
    return tensor.ten_p(I1, I2, 1)


def qua_m(I1: list, I2: list) -> list:
    TE1 = f"{qua_m.__name__}: Incorrect type of I1"
    TE2 = f"{qua_m.__name__}: Incorrect type of I2"
    if not isqua(I1):
        raise TypeError(TE1)
    if not isqua(I2):
        raise TypeError(TE2)
    return tensor.ten_m(I1, I2, 1)


def sca_qua_mul(I1: int | float, I2: list) -> list:
    TE1 = f"{sca_qua_mul.__name__}: Incorrect type of I1"
    TE2 = f"{sca_qua_mul.__name__}: Incorrect type of I2"
    if not tensor.isten(I1, 0):
        raise TypeError(TE1)
    if not isqua(I2):
        return TypeError(TE2)
    return tensor.sca_ten_mul(I1, I2, 1)


def qua_opp(I: list) -> list:
    TE1 = f"{qua_opp.__name__}: Incorrect type of I"
    if not isqua(I):
        raise TypeError(TE1)
    return tensor.ten_opp(I, 1)


def qua_mul(I1: list, I2: list) -> list:
    TE1 = f"{qua_mul.__name__}: Incorrect type of I1"
    TE2 = f"{qua_mul.__name__}: Incorrect type of I2"
    if not isqua(I1):
        raise TypeError(TE1)
    if not isqua(I2):
        raise TypeError(TE2)
    O = []
    O_append = O.append
    O_append(I1[0] * I2[0] - I1[1] * I2[1] - I1[2] * I2[2] - I1[3] * I2[3])
    O_append(I1[0] * I2[1] + I1[1] * I2[0] + I1[2] * I2[3] - I1[3] * I2[2])
    O_append(I1[0] * I2[2] - I1[1] * I2[3] + I1[2] * I2[0] + I1[3] * I2[1])
    O_append(I1[0] * I2[3] + I1[1] * I2[2] - I1[2] * I2[1] + I1[3] * I2[0])
    return O


def qua_inv(I: list) -> list:
    # Extra Condition : qua_mod(I) != 0
    TE1 = f"{qua_inv.__name__}: Incorrect type of I"
    VE1 = f"{qua_inv.__name__}: Incorrect value of qua_mod(I)"
    if not isqua(I):
        raise TypeError(TE1)
    if qua_mod(I) == 0:
        raise ValueError(VE1)
    O = sca_qua_mul(1 / (qua_mod(I) ** 2), qua_conj(I))
    return O


def rot(vec: list, axis: list, ang: int | float) -> list:
    # Extra Condition : qua_mod(axis) != 0
    TE1 = f"{rot.__name__}: Incorrect type of vec"
    TE2 = f"{rot.__name__}: Incorrect type of axis"
    TE3 = f"{rot.__name__}: Incorrect type of ang"
    VE1 = f"{rot.__name__}: Incorrect value of vec"
    VE2 = f"{rot.__name__}: Incorrect value of axis"
    VE3 = f"{rot.__name__}: Incorrect value of qua_mod(axis)"
    if not isqua(vec):
        raise TypeError(TE1)
    if not math.isclose(vec[0], 0):
        raise ValueError(VE1)
    if not isqua(axis):
        raise TypeError(TE2)
    if not math.isclose(axis[0], 0):
        raise ValueError(VE2)
    if qua_mod(axis) == 0:
        raise ValueError(VE3)
    if not tensor.isten(ang, 0):
        raise TypeError(TE3)
    math_sin = math.sin
    unit = qua_unit(axis)
    exp = [
        math.cos(ang / 2),
        math_sin(ang / 2) * unit[1],
        math_sin(ang / 2) * unit[2],
        math_sin(ang / 2) * unit[3],
    ]
    result = qua_mul(qua_mul(exp, vec), qua_inv(exp))
    return result


def qua_vec(I: list) -> list:
    TE1 = f"{qua_vec.__name__}: Incorrect type of I"
    if not isqua(I):
        raise TypeError(TE1)
    O = [I[1], I[2], I[3]]
    return O


def vec_qua(I: list) -> list:
    TE1 = f"{vec_qua.__name__}: Incorrect type of I"
    if type(I) != list:
        raise TypeError(TE1)
    if not isqua([0] + I):
        raise TypeError(TE1)
    O = [0] + I
    return O