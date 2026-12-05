import math

import lib.pre_tensor as pre_tensor


def isten(I: any, dim: int) -> bool:
    TE1 = f"{isten.__name__}: Incorrect type of dim"
    if not isinstance(I, (int, float, list)):
        return False
    if not isinstance(dim, (int, float)):
        raise TypeError(TE1)
    int_dim = int(dim)
    if int_dim < 0:
        int_dim = 0
    result = pre_tensor.isten(I, int_dim)
    if result == False:
        return False
    else:
        return True


def sca_rng_format(I1: int | float, I2: list) -> int | float:
    TE1 = f"{sca_rng_format.__name__}: Incorrect type of I1"
    TE2 = f"{sca_rng_format.__name__}: Incorrect type of I2"
    VE1 = f"{sca_rng_format.__name__}: Incorrect value of I2"
    if not isinstance(I1, (int, float)):
        raise TypeError(TE1)
    if not isten(I2, 2):
        raise TypeError(TE2)
    for e in range(len(I2)):
        if len(I2[e]) != 2:
            raise ValueError(VE1)
        if e == 0:
            I = I1
        E1 = I2[e][0]
        E2 = I2[e][1]
        if E2 == 1:
            if I < E1:
                O = E1
            else:
                O = I
        elif E2 == 2:
            if I > E1:
                O = E1
            else:
                O = I
        I = O
    return O


def ten_size(I: list, dim: int) -> int:
    TE1 = f"{ten_size.__name__}: Incorrect type of I"
    TE2 = f"{ten_size.__name__}: Incorrect type of dim"
    if not isinstance(dim, (int, float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim, [[1, 1]]))
    if not isten(I, dim):
        raise TypeError(TE1)
    return pre_tensor.ten_size(I, dim)


def zero_ten(dim: int, size: int) -> int | list:
    VE1 = f"{zero_ten.__name__}: Incorrect value of dim"
    VE2 = f"{zero_ten.__name__}: Incorrect value of size"
    if not isinstance(dim, (int, float)):
        raise ValueError(VE1)
    if not isinstance(size, (int, float)):
        raise ValueError(VE2)
    E = int(sca_rng_format(dim, [[0, 1]]))
    T = int(sca_rng_format(size, [[1, 1]]))
    return pre_tensor.zero_ten(E,T)


def ten_f(I: list, dim: int, size: int) -> list:
    VE1 = f"{ten_f.__name__}: Incorrect value of dim"
    VE2 = f"{ten_f.__name__}: Incorrect value of size"
    TE1 = f"{ten_f.__name__}: Incorrect type of I"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[1,1]]))
    if not isten(I, E):
        raise TypeError(TE1)
    if not isinstance(size,(int,float)):
        raise TypeError(VE2)
    T = int(sca_rng_format(size,[[1,1]]))
    return pre_tensor.ten_f(I, E, T)


def ten_f_sgl(I: list, dim: int) -> list:
    VE1 = f"{ten_f_sgl.__name__}: Incorrect value of dim"
    TE1 = f"{ten_f_sgl.__name__}: Incorrect type of I"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[1,1]]))
    if not isten(I, E):
        raise TypeError(TE1)
    return ten_f(I, E, ten_size(I, E))


def ten_f_dbl(I1: list, dim1: int, I2: list, dim2: int) -> tuple:
    VE1 = f"{ten_f_dbl.__name__}: Incorrect value of dim1"
    VE2 = f"{ten_f_dbl.__name__}: Incorrect value of dim2"
    TE1 = f"{ten_f_dbl.__name__}: Incorrect type of I1"
    TE2 = f"{ten_f_dbl.__name__}: Incorrect type of I2"
    if not isinstance(dim1,(int,float)):
        raise ValueError(VE1)
    E1 = int(sca_rng_format(dim1,[[1,1]]))
    if not isinstance(dim2,(int,float)):
        raise ValueError(VE2)
    E2 = int(sca_rng_format(dim2,[[1,1]]))
    if not isten(I1, E1):
        raise TypeError(TE1)
    if not isten(I2, E2):
        raise TypeError(TE2)
    size = max([ten_size(I1, E1), ten_size(I2, E2)])
    O1, O2 = ten_f(I1, E1, size), ten_f(I2, E2, size)
    return (O1, O2)


def ten_isclose(I1: int | float | list, I2: int | float | list, dim: int) -> bool:
    VE1 = f"{ten_isclose.__name__}: Incorrect value of dim"
    TE1 = f"{ten_isclose.__name__}: Incorrect type of I1"
    TE2 = f"{ten_isclose.__name__}: Incorrect type of I2"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[0,1]]))
    if not isten(I1, E):
        raise TypeError(TE1)
    if not isten(I2, E):
        raise TypeError(TE2)
    J1, J2 = ten_f_dbl(I1, E, I2, E)[0], ten_f_dbl(I1, E, I2, E)[1]
    O = pre_tensor.ten_isclose(J1, J2, E)
    if O == False:
        return False
    else:
        return True


def ten_p(
    I1: int | float | list, I2: int | float | list, dim: int
) -> int | float | list:
    VE1 = f"{ten_p.__name__}: Incorrect value of dim"
    TE1 = f"{ten_p.__name__}: Incorrect type of I1"
    TE2 = f"{ten_p.__name__}: Incorrect type of I2"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[0,1]]))
    if not isten(I1, E):
        raise TypeError(TE1)
    if not isten(I2, E):
        raise TypeError(TE2)
    if E != 0:
        J1, J2 = ten_f_dbl(I1, E, I2, E)[0], ten_f_dbl(I1, E, I2, E)[1]
        return pre_tensor.ten_p(J1, J2, E)
    else:
        return I1 + I2


def ten_ele_sum(I: list, dim: int) -> float:
    VE1 = f"{ten_ele_sum.__name__}: Incorrect value of dim"
    TE1 = f"{ten_ele_sum.__name__}: Incorrect type of I"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[1,1]]))
    if not isten(I, E):
        raise TypeError(TE1)
    return pre_tensor.ten_ele_sum(I, E)


def sca_ten_mul(
    I1: int | float, I2: int | float | list, dim: int
) -> int | float | list:
    VE1 = f"{sca_ten_mul.__name__}: Incorrect value of I1"
    VE2 = f"{sca_ten_mul.__name__}: Incorrect value of dim"
    TE1 = f"{sca_ten_mul.__name__}: Incorrect type of I2"
    if not isten(I1, 0):
        raise ValueError(VE1)
    if not isinstance(dim,(int,float)):
        raise ValueError(VE2)
    E = int(sca_rng_format(dim,[[0,1]]))
    if not isten(I2,E):
        raise TypeError(TE1)
    return pre_tensor.sca_ten_mul(I1, I2, E)


def ten_opp(I: int | float | list, dim: int) -> int | float | list:
    VE1 = f"{ten_opp.__name__}: Incorrect value of dim"
    TE1 = f"{ten_opp.__name__}: Incorrect type of I"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[0,1]]))
    if not isten(I, E):
        raise TypeError(TE1)
    return sca_ten_mul(-1, I, E)


def ten_m(
    I1: int | float | list, I2: int | float | list, dim: int
) -> int | float | list:
    VE1 = f"{ten_m.__name__}: Incorrect value of dim"
    TE1 = f"{ten_m.__name__}: Incorrect type of I1"
    TE2 = f"{ten_m.__name__}: Incorrect type of I2"
    if not isinstance(dim,(int,float)):
        raise ValueError(VE1)
    E = int(sca_rng_format(dim,[[0,1]]))
    if not isten(I1, E):
        raise TypeError(TE1)
    if not isten(I2, E):
        return TypeError(TE2)
    J2 = ten_opp(I2, E)
    return ten_p(I1, J2, E)


def vec_mod(I: list) -> float:
    TE1 = f"{vec_mod.__name__}: Incorrect type of I"
    if not isten(I, 1):
        raise TypeError(TE1)
    sq_sum = sum([I[e] ** 2 for e in range(len(I))])
    O = math.sqrt(sq_sum)
    return O


def vec_dist(I1: list, I2: list) -> float:
    TE1 = f"{vec_dist.__name__}: Incorrect type of I1"
    TE2 = f"{vec_dist.__name__}: Incorrect type of I2"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    J1, J2 = ten_f_dbl(I1, 1, I2, 1)[0], ten_f_dbl(I1, 1, I2, 1)[1]
    K = ten_m(J1, J2, 1)
    O = vec_mod(K)
    return O


def vec_unit(I: list) -> list:
    # Extra Condition : vec_mod(I) != 0
    TE1 = f"{vec_unit.__name__}: Incorrect type of I"
    VE1 = f"{vec_unit.__name__}: Incorrect value of vec_mod(I)"
    if not isten(I, 1):
        raise TypeError(TE1)
    if vec_mod(I) == 0:
        raise ValueError(VE1)
    O = sca_ten_mul(1 / vec_mod(I), I, 1)
    return O


def vec_col_judge(I1: list, I2: list) -> bool:
    # Extra Condition : vec_mod(I1) != 0
    # Extra Condition : vec_mod(I2) != 0
    TE1 = f"{vec_col_judge.__name__}: Incorrect type of I1"
    VE1 = f"{vec_col_judge.__name__}: Incorrect value of vec_mod(I1)"
    TE2 = f"{vec_col_judge.__name__}: Incorrect type of I2"
    VE2 = f"{vec_col_judge.__name__}: Incorrect value of vec_mod(I2)"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if vec_mod(I1) == 0:
        raise ValueError(VE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    if vec_mod(I2) == 0:
        raise ValueError(VE2)
    J1, J2 = ten_f_dbl(I1, 1, I2, 1)[0], ten_f_dbl(I1, 1, I2, 1)[1]
    K1, K2 = vec_unit(J1), vec_unit(J2)
    if ten_isclose(K1, K2, 1) or ten_isclose(ten_opp(K1, 1), K2, 1):
        return True
    else:
        return False


def vec_col_dir_judge(I1: list, I2: list) -> bool | None:
    # Extra Condition : vec_mod(I1) != 0
    # Extra Condition : vec_mod(I2) != 0
    TE1 = f"{vec_col_dir_judge.__name__}: Incorrect type of I1"
    VE1 = f"{vec_col_dir_judge.__name__}: Incorrect value of vec_mod(I1)"
    TE2 = f"{vec_col_dir_judge.__name__}: Incorrect type of I2"
    VE2 = f"{vec_col_dir_judge.__name__}: Incorrect value of vec_mod(I2)"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if vec_mod(I1) == 0:
        raise ValueError(VE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    if vec_mod(I2) == 0:
        raise ValueError(VE2)
    J1, J2 = ten_f_dbl(I1, 1, I2, 1)[0], ten_f_dbl(I1, 1, I2, 1)[1]
    K1, K2 = vec_unit(J1), vec_unit(J2)
    if vec_col_judge(I1, I2):
        if ten_isclose(K1, K2, 1):
            return True
        else:
            return False
    else:
        return


def vec_dot(I1: list, I2: list) -> float:
    TE1 = f"{vec_dot.__name__}: Incorrect type of I1"
    TE2 = f"{vec_dot.__name__}: Incorrect type of I2"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    J1, J2 = ten_f_dbl(I1, 1, I2, 1)[0], ten_f_dbl(I1, 1, I2, 1)[1]
    O = sum([J1[e] * J2[e] for e in range(len(J1))])
    return O


def vec_cross(I1: list, I2: list) -> list:
    TE1 = f"{vec_cross.__name__}: Incorrect type of I1"
    TE2 = f"{vec_cross.__name__}: Incorrect type of I2"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if len(I1) > 3:
        raise TypeError(TE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    if len(I2) > 3:
        raise TypeError(TE2)
    J1, J2 = ten_f(I1, 1, 3), ten_f(I2, 1, 3)
    O = [
        I1[1] * I2[2] - I1[2] * I2[1],
        I1[2] * I2[0] - I1[0] * I2[2],
        I1[0] * I2[1] - I1[1] * I2[0],
    ]
    return O


def mat_vec_mul(I1: list, I2: list) -> list:
    TE1 = f"{mat_vec_mul.__name__}: Incorrect type of I1"
    TE2 = f"{mat_vec_mul.__name__}: Incorrect type of I2"
    if not isten(I1, 2):
        raise TypeError(TE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    J1, J2 = ten_f_dbl(I1, 2, I2, 1)[0], ten_f_dbl(I1, 2, I2, 1)[1]
    pre_O = [sca_ten_mul(J2[e1], J1[e1], 1) for e1 in range(len(J1))]
    O = [sum([pre_O[e3][e2] for e3 in range(len(J1))]) for e2 in range(len(J1))]
    return O


def mat_mul(I1: list, I2: list) -> list:
    TE1 = f"{mat_mul.__name__}: Incorrect type of I1"
    TE2 = f"{mat_mul.__name__}: Incorrect type of I2"
    if not isten(I1, 2):
        raise TypeError(TE1)
    if not isten(I2, 2):
        raise TypeError(TE2)
    J1, J2 = ten_f_dbl(I1, 2, I2, 2)[0], ten_f_dbl(I1, 2, I2, 2)[1]
    O = [mat_vec_mul(J1, J2[e]) for e in range(len(J1))]
    return O


def vec_ang(I1: list, I2: list) -> float:
    # Extra Condition : vec_mod(I1) != 0
    # Extra Condition : vec_mod(I2) != 0
    TE1 = f"{vec_ang.__name__}: Incorrect type of I1"
    VE1 = f"{vec_ang.__name__}: Incorrect value of vec_mod(I1)"
    TE2 = f"{vec_ang.__name__}: Incorrect type of I2"
    VE2 = f"{vec_ang.__name__}: Incorrect value of vec_mod(I2)"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if not isten(I2, 1):
        raise TypeError(TE2)
    if vec_mod(I1) == 0:
        raise ValueError(VE1)
    if vec_mod(I2) == 0:
        raise ValueError(VE2)
    i = vec_dot(I1, I2) / (vec_mod(I1) * vec_mod(I2))
    O = math.acos(sca_rng_format(i, [[-1, 1], [1, 2]]))
    return O


def vec_cut(I1: list, I2: int | float) -> list:
    # Extra Condition : vec_mod(I1) != 0
    TE1 = f"{vec_cut.__name__}: Incorrect type of I1"
    VE1 = f"{vec_cut.__name__}: Incorrect value of vec_mod(I1)"
    TE2 = f"{vec_cut.__name__}: Incorrect type of I2"
    if not isten(I1, 1):
        raise TypeError(TE1)
    if vec_mod(I1) == 0:
        raise ValueError(VE1)
    if not isten(I2, 0):
        raise TypeError(TE2)
    O = sca_ten_mul(I2 / vec_mod(I1), I1, 1)
    return O


def sca_acos(I:int|float)->float:
    TE1 = f"{sca_acos.__name__}: Incorrect type of I"
    if not isinstance(I,(int,float)):
        raise TypeError(TE1)
    O = math.acos(sca_rng_format(I,[[-1,1],[1,2]]))
    return O


def sca_asin(I:int|float)->float:
    TE1 = f"{sca_asin.__name__}: Incorrect type of I"
    if not isinstance(I,(int,float)):
        raise TypeError(TE1)
    O = math.asin(sca_rng_format(I,[[-1,1],[1,2]]))
    return O