import math

import lib.tensor as tensor
import lib.quaternion as quaternion


def isPt(I: any) -> bool:
    if not tensor.isten(I, 1):
        return False
    if len(I) != 3:
        return False
    return True


class Vector:
    def __init__(self, D: list, P: list):
        if isPt(D) and isPt(P):
            if tensor.vec_mod(D) != 0:
                C = True
            else:
                C = False
        else:
            C = False
        if C:
            self.D = D
            self.P = P
            self.Pt1 = tensor.ten_p(self.D, self.P, 1)
            self.Pt2 = self.P
            self.dispmode = "V"
            self.welldef = True
        elif not C:
            self.welldef = False


class Plane:
    def __init__(self, D1: list, D2: list, P: list):
        if isPt(D1) and isPt(D2) and isPt(P):
            if (
                tensor.vec_mod(D1) != 0
                and tensor.vec_mod(D2) != 0
                and tensor.vec_col_judge(D1, D2) == False
            ):
                C = True
            else:
                C = False
        else:
            C = False
        if C:
            self.D1 = D1
            self.D2 = D2
            self.P = P
            self.Pt1 = tensor.ten_p(self.D1, self.P, 1)
            self.Pt2 = tensor.ten_p(self.D2, self.P, 1)
            self.Pt3 = self.P
            self.V1 = Vector(self.D1, self.P)
            self.V2 = Vector(self.D2, self.P)
            self.V3 = Vector(self.D1, self.Pt2)
            self.V4 = Vector(self.D2, self.Pt1)
            self.Vn = Vector(tensor.vec_cross(self.D1, self.D2), self.P)
            self.dispmode = "P"
            self.welldef = True
        elif not C:
            self.welldef = False


def isV(I: any) -> bool:
    if not isinstance(I, Vector):
        return False
    if not I.welldef:
        return False
    return True


def isP(I: any) -> bool:
    if not isinstance(I, Plane):
        return False
    if not I.welldef:
        return False
    return True


def Pt_V(I1: list, I2: list) -> Vector:
    TE1 = f"{Pt_V.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_V.__name__}: Incorrect type of I2"
    if not isPt(I1):
        raise TypeError(TE1)
    if not isPt(I2):
        raise TypeError(TE2)
    O = Vector(tensor.ten_m(I1, I2, 1), I2)
    return O


def Pt_P(I1: list, I2: list, I3: list) -> Plane:
    TE1 = f"{Pt_P.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_P.__name__}: Incorrect type of I2"
    TE3 = f"{Pt_P.__name__}: Incorrect type of I3"
    tensor_ten_m = tensor.ten_m
    if not isPt(I1):
        raise TypeError(TE1)
    if not isPt(I2):
        raise TypeError(TE2)
    if not isPt(I3):
        raise TypeError(TE3)
    O = Plane(tensor_ten_m(I1, I3, 1), tensor_ten_m(I2, I3, 1), I3)
    return O


def V_rot(I: Vector, axis: list, ang: int | float) -> Vector:
    # Extra Condition : tensor.vec_mod(axis) != 0
    TE1 = f"{V_rot.__name__}: Incorrect type of I"
    TE2 = f"{V_rot.__name__}: Incorrect type of axis"
    TE3 = f"{V_rot.__name__}: Incorrect type of ang"
    VE1 = f"{V_rot.__name__}: Incorrect value of tensor.vec_mod(axis)"
    if not isV(I):
        raise TypeError(TE1)
    if not isPt(axis):
        raise TypeError(TE2)
    if not isinstance(ang, (int, float)):
        raise TypeError(TE3)
    if tensor.vec_mod(axis) == 0:
        raise ValueError(VE1)
    O = Pt_V(
        quaternion.qua_vec(quaternion.rot([0] + I.Pt1, [0] + axis, ang)),
        quaternion.qua_vec(quaternion.rot([0] + I.Pt2, [0] + axis, ang)),
    )


def V_mod(I: Vector) -> float:
    TE1 = f"{V_mod.__name__}: Incorrect type of I"
    if not isV(I):
        raise TypeError(TE1)
    return tensor.vec_mod(I.D)


def Pt_V_judge(I1: list, I2: Vector) -> bool:
    TE1 = f"{Pt_V_judge.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_V_judge.__name__}: Incorrect type of I2"
    if not isPt(I1):
        raise TypeError(TE1)
    if not isV(I2):
        raise TypeError(TE2)
    if I1 == I2.P:
        return True
    else:
        J = tensor.ten_m(I1, I2.P, 1)
        return tensor.vec_col_judge(J, I2.D)


def Pt_P_judge(I1: list, I2: Plane) -> bool | str:
    TE1 = f"{Pt_P_judge.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_P_judge.__name__}: Incorrect type of I2"
    if not isPt(I1):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    J2_0, J2_1, J2_2 = I2.Pt1, I2.Pt2, I2.Pt3
    tensor_ten_m = tensor.ten_m
    if I1 == J2_0 or I1 == J2_1 or I1 == J2_2:
        return True
    elif Pt_V_judge(I1, Pt_V(J2_0, J2_1)):
        return True
    elif tensor.vec_col_judge(
        I2.Vn.D,
        tensor.vec_cross(tensor_ten_m(I1, J2_0, 1), tensor_ten_m(I1, J2_1, 1)),
    ):
        return True
    else:
        det = tensor.vec_dot(tensor_ten_m(I1, J2_2, 1), tensor.vec_cross(I2.D1, I2.D2))
        if det < 0:
            return "Left"
        if det > 0:
            return "Right"


def V_P_judge(I1: Vector, I2: Plane) -> str:
    TE1 = f"{V_P_judge.__name__}: Incorrect type of I1"
    TE2 = f"{V_P_judge.__name__}: Incorrect type of I2"
    if not isV(I1):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    C1 = str(Pt_P_judge(I1.Pt1, I2))
    C2 = str(Pt_P_judge(I1.Pt2, I2))
    result = {
        "Left": {"Left": "v|", "True": "<-|", "Right": "<|-"},
        "True": {"Left": "->|", "True": "v", "Right": "|<-"},
        "Right": {"Left": "-|>", "True": "|->", "Right": "|v"},
    }
    return result[C1][C2]


def L_P_judge(I1: Vector, I2: Plane) -> str:
    TE1 = f"{L_P_judge.__name__}: Incorrect type of I1"
    TE2 = f"{L_P_judge.__name__}: Incorrect type of I2"
    if not isV(I1):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    J1 = Vector(I1.D, [0, 0, 0])
    J2 = Plane(I2.D1, I2.D2, [0, 0, 0])
    if Pt_P_judge(J1.Pt1, J2) == True and Pt_P_judge(J1.Pt2, J2) == True:
        if Pt_P_judge(I1.Pt1, I2) == True and Pt_P_judge(I1.Pt2, I2) == True:
            return "Coincident"
        else:
            return "Parallel"
    else:
        return "Intersecting"


def L_P_int(I1: Vector, I2: Plane) -> list | None:
    TE1 = f"{L_P_int.__name__}: Incorrect type of I1"
    TE2 = f"{L_P_int.__name__}: Incorrect type of I2"
    if not isV(I1):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    if L_P_judge(I1, I2) == "Coincident" or L_P_judge(I1, I2) == "Parallel":
        return
    J1 = Vector(I1.D, [0, 0, 0])
    J2 = Plane(I2.D1, I2.D2, tensor.ten_m(I2.P, I1.P, 1))
    x1, y1, z1 = J2.D1[0], J2.D1[1], J2.D1[2]
    x2, y2, z2 = J2.D2[0], J2.D2[1], J2.D2[2]
    x3, y3, z3 = J1.D[0], J1.D[1], J1.D[2]
    x4, y4, z4 = J2.P[0], J2.P[1], J2.P[2]
    p1, p2, p3, p4, p5, p6, p7 = (
        (x3 == 0 and y3 == 0 and z3 != 0),
        (x3 == 0 and y3 != 0 and z3 == 0),
        (x3 == 0 and y3 != 0 and z3 != 0),
        (x3 != 0 and y3 == 0 and z3 == 0),
        (x3 != 0 and y3 == 0 and z3 != 0),
        (x3 != 0 and y3 != 0 and z3 == 0),
        (x3 != 0 and y3 != 0 and z3 != 0),
    )
    k1, k2, k3, k4, k5, k6, k7, k8, k9 = (
        x3 * y1 - x1 * y3,
        x2 * y3 - x3 * y2,
        x3 * y4 - x4 * y3,
        y2 * z3 - y3 * z2,
        y3 * z1 - y1 * z3,
        y3 * z4 - y4 * z3,
        z2 * x3 - z3 * x2,
        z3 * x1 - z1 * x3,
        z3 * x4 - z4 * x3,
    )
    if p4 or p5 or p6 or p7:
        a = (k3 * k7 - k2 * k9) / (k2 * k8 - k1 * k7)
        b = (k3 * k8 - k1 * k9) / (k2 * k8 - k1 * k7)
    if p2 or p3 or p6 or p7:
        a = (k2 * k6 - k3 * k4) / (k1 * k4 - k2 * k5)
        b = (k1 * k6 - k3 * k5) / (k1 * k4 - k2 * k5)
    if p1 or p3 or p5 or p7:
        a = (k4 * k9 - k6 * k7) / (k5 * k7 - k4 * k8)
        b = (k5 * k9 - k6 * k8) / (k5 * k7 - k4 * k8)
    O = [
        a * x1 + b * x2 + x4 + I1.P[0],
        a * y1 + b * y2 + y4 + I1.P[1],
        a * z1 + b * z2 + z4 + I1.P[2],
    ]
    return O


def V_P_cut(I1: Vector | None, I2: Plane, area: str) -> Vector | None:
    TE1 = f"{V_P_cut.__name__}: Incorrect type of I1"
    TE2 = f"{V_P_cut.__name__}: Incorrect type of I2"
    VE1 = f"{V_P_cut.__name__}: Incorrect value of area"
    if not (isV(I1) or I1 == None):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    if not (area == "Left" or area == "Right"):
        raise ValueError(VE1)
    if I1 == None:
        return None
    else:
        C1 = V_P_judge(I1, I2)
        C2 = area
        I = L_P_int(I1, I2)
        J1_0, J1_1 = I1.Pt1, I1.Pt2
        result = {
            "v|": {"Left": I1, "Right": None},
            "|v": {"Left": None, "Right": I1},
            "<|-": {"Left": Pt_V(J1_0, I), "Right": Pt_V(I, J1_1)},
            "-|>": {"Left": Pt_V(I, J1_1), "Right": Pt_V(J1_0, I)},
            "->|": {"Left": I1, "Right": None},
            "<-|": {"Left": I1, "Right": None},
            "|<-": {"Left": None, "Right": I1},
            "|->": {"Left": None, "Right": I1},
            "v": {"Left": None, "Right": None},
        }
        return result[C1][C2]


def P_P_cut(I1: Plane | None, I2: Plane, area: str) -> Vector | None:
    TE1 = f"{P_P_cut.__name__}: Incorrect type of I1"
    TE2 = f"{P_P_cut.__name__}: Incorrect type of I2"
    VE1 = f"{P_P_cut.__name__}: Incorrect value of area"
    if not (isP(I1) or I1 == None):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    if not (area == "Left" or area == "Right"):
        raise ValueError(VE1)
    if I1 == None:
        return None
    side1 = V_P_cut(I1.V1, I2, area)
    side2 = V_P_cut(I1.V2, I2, area)
    side3 = V_P_cut(I1.V3, I2, area)
    side4 = V_P_cut(I1.V4, I2, area)
    result = []
    for s in [[I1.V1, side1], [I1.V2, side2], [I1.V3, side3], [I1.V4, side4]]:
        if s[1] != None and s[1] != s[0]:
            result.append(L_P_int(s, I2))
    if len(result == 2):
        O = Pt_V(result[0], result[1])
    else:
        O = None
    return O


def Pt_P_dist(I1: list, I2: Plane) -> float:
    TE1 = f"{Pt_P_dist.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_P_dist.__name__}: Incorrect type of I2"
    if not isPt(I1):
        raise TypeError(TE1)
    if not isP(I2):
        raise TypeError(TE2)
    J1 = Vector(I2.Vn.D, I1)
    O = L_P_int(J1, I2)
    return O


def isG(I: any) -> bool:
    try:
        test = I.dispmode
    except:
        return False
    return True


def Pt_coord(I: list) -> tuple:
    # Extra Condition : tensor.vec_mod(I) != 0
    TE1 = f"{Pt_coord.__name__}: Incorrect type of I"
    VE1 = f"{Pt_coord.__name__}: Incorrect value of I"
    if not isPt(I):
        raise TypeError(TE1)
    if tensor.vec_mod(I) == 0:
        raise ValueError(VE1)
    J = tensor.vec_unit(I)
    tensor_sca_rng_format = tensor.sca_rng_format
    K = [
        tensor_sca_rng_format(J[0], [[-1, 1], [1, 2]]),
        tensor_sca_rng_format(J[1], [[-1, 1], [1, 2]]),
        tensor_sca_rng_format(J[2], [[-1, 1], [1, 2]]),
    ]
    lat = tensor.sca_asin(K[2])
    lon = tensor.sca_acos(K[0] / math.cos(lat))
    alt = tensor.vec_mod(I)
    O = (lon, lat, alt)
    return O


def coord_Pt(lon: int | float, lat: int | float, alt: int | float) -> list:
    TE1 = f"{coord_Pt.__name__}: Incorrect type of lon"
    TE2 = f"{coord_Pt.__name__}: Incorrect type of lat"
    TE3 = f"{coord_Pt.__name__}: Incorrect type of alt"
    if not isinstance(lon, (int, float)):
        raise TypeError(TE1)
    if not isinstance(lat, (int, float)):
        raise TypeError(TE2)
    if not isinstance(alt, (int, float)):
        raise TypeError(TE3)
    unit = [math.cos(lon) * math.cos(lat), math.sin(lon) * math.cos(lat), math.sin(lat)]
    O = tensor.vec_cut(unit, alt)
    return O


def Pt_rot(I: list, lon: int | float, lat: int | float) -> list:
    TE1 = f"{Pt_rot.__name__}: Incorrect type of lon"
    TE2 = f"{Pt_rot.__name__}: Incorrect type of lat"
    TE3 = f"{Pt_rot.__name__}: Incorrect type of I"
    if not isinstance(lon, (int, float)):
        raise TypeError(TE1)
    if not isinstance(lat, (int, float)):
        raise TypeError(TE2)
    if not isPt(I):
        raise TypeError(TE3)
    coord = Pt_coord(I)
    O = coord_Pt(coord[0] + lon, coord[1] + lat, coord[2])
    return O


class Cuboid:
    def __init__(self, size: list, axis: list, ang: int | float, P: list):
        if isPt(size) and isPt(axis) and isinstance(ang, (int, float)) and isPt(P):
            if tensor.vec_mod(axis) != 0:
                C = True
            else:
                C = False
        else:
            C = False
        if C:
            self.dispmode = "Cb"
            self.size = size
            self.axis = axis
            self.ang = ang
            self.P = P
            self.welldef = True
            std = [
                [0, 1, 1, 1],
                [0, 1, 1, -1],
                [0, 1, -1, 1],
                [0, 1, -1, -1],
                [0, -1, 1, 1],
                [0, -1, 1, -1],
                [0, -1, -1, 1],
                [0, -1, -1, -1],
            ]
            F_scale = lambda I, J: [0, I[1] * J[0], I[2] * J[1], I[3] * J[2]]
            F_rot = lambda I, J, K: quaternion.rot(I, J + [0], K)
            F_move = lambda I, J: [I[1] + J[0], I[2] + J[1], I[3] + J[2]]
            Pts = [
                F_move(F_rot(F_scale(std[p], size), axis, ang), P)
                for p in range(len(std))
            ]
        elif not C:
            self.welldef = False


def isCb(I: any) -> bool:
    if not isinstance(I, Cuboid):
        return False
    if not I.welldef:
        return False
    return True