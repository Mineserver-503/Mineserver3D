import math
import tkinter

import lib.quaternion as quaternion
import lib.tensor as tensor
import lib.geometry as geometry


class Camera:
    def __init__(
        self,
        mode: str,
        fov: int | float,
        aspect: int | float,
        near: int | float,
        far: int | float,
        eye: geometry.Vector,
        D:geometry.Vector
    ):
        if not (mode == "persp" or mode == "ortho"):
            C = False
        if not isinstance(fov, (int, float)):
            C = False
        if not isinstance(aspect, (int, float)):
            C = False
        if not isinstance(near, (int, float)):
            C = False
        if not isinstance(far, (int, float)):
            C = False
        if not geometry.isV(eye):
            C = False
        if eye.D[0] == 0 and eye.D[1] == 0:
            C = False
        if not geometry.isV(D):
            C = False
        if D.P != eye.P:
            C = False
        if D.D[0] != 0 or D.D[1] != 0 or D.D[2] == 0:
            C = False
        C = True
        if not C:
            self.welldef = False
        else:
            tensor_sca_rng_format = tensor.sca_rng_format
            geometry_Vector = geometry.Vector
            tensor_vec_cut = tensor.vec_cut
            math_pi = math.pi
            math_tan = math.tan
            tensor_vec_cross = tensor.vec_cross
            geometry_Plane = geometry.Plane
            tensor_sca_ten_mul = tensor.sca_ten_mul

            self.welldef = True
            self.mode = mode
            self.aspect = tensor_sca_rng_format(aspect, [[1 / 3, 1], [3, 2]])
            self.near = tensor_sca_rng_format(near, [[1 / 20, 1]])
            self.far = tensor_sca_rng_format(far, [[self.near + 10, 1]])
            self.eye = eye
            self.D = D
            self.near_V = geometry_Vector(
                tensor_vec_cut(self.eye.D, self.near), self.eye.P
            )
            self.near_orig = self.near_V.Pt1
            if self.mode == "persp":
                self.fov = tensor_sca_rng_format(
                    fov, [[math_pi / 6, 1], [2 * math_pi / 3, 2]]
                )
                self.near_X_mod = math_tan(self.fov / 2) * self.aspect * self.near
                self.near_Y_mod = math_tan(self.fov / 2) * self.near
            else:
                self.fov = tensor_sca_rng_format(fov, [[1, 1], [1000, 2]])
                self.near_X_mod = self.fov * self.aspect / 2
                self.near_Y_mod = self.fov / 2
            self.near_X = geometry_Vector(
                tensor_vec_cut(
                    tensor_vec_cross(
                        [self.near_V.D[0], self.near_V.D[1], 0], self.D.D
                    ),
                    self.near_X_mod,
                ),
                self.near_orig,
            )
            self.near_Y = geometry_Vector(
                tensor_vec_cut(
                    tensor_vec_cross(self.near_X.D, self.near_V.D),
                    self.near_Y_mod,
                ),
                self.near_orig,
            )

            self.near_P = geometry_Plane(self.near_X.D, self.near_Y.D, self.near_orig)
            self.far_V = geometry_Vector(
                tensor_vec_cut(self.eye.D, self.far), self.eye.P
            )
            self.far_orig = self.far_V.Pt1

            if self.mode == "persp":
                self.far_X = geometry_Vector(
                    tensor_sca_ten_mul(self.far / self.near, self.near_X.D, 1),
                    self.far_orig,
                )
                self.far_Y = geometry_Vector(
                    tensor_sca_ten_mul(self.far / self.near, self.near_Y.D, 1),
                    self.far_orig,
                )
            else:
                self.far_X = geometry_Vector(self.near_X.D, self.far_orig)
                self.far_Y = geometry_Vector(self.near_Y.D, self.far_orig)
            self.far_P = geometry_Plane(self.far_X.D, self.far_Y.D, self.far_orig)


def isC(I: any) -> bool:
    if not isinstance(I, Camera):
        return False
    if not I.welldef:
        return False
    return True


def Pt_C_judge(I1: list, I2: Camera) -> str:
    TE1 = f"{Pt_C_judge.__name__}: Incorrect type of I1"
    TE2 = f"{Pt_C_judge.__name__}: Incorrect type of I2"
    geometry_Pt_P_judge = geometry.Pt_P_judge
    if not geometry.isPt(I1):
        raise TypeError(TE1)
    if not isC(I2):
        raise TypeError(TE2)
    geometry_Pt_P_judge_near = geometry_Pt_P_judge(I1, I2.near_P)
    geometry_Pt_P_judge_far = geometry_Pt_P_judge(I1, I2.far_P)
    if geometry_Pt_P_judge_near == "Right":
        return "OutNear"
    if geometry_Pt_P_judge_near == True:
        return "Near"
    if geometry_Pt_P_judge_near == "Left" and geometry_Pt_P_judge_far == "Right":
        return "In"
    if geometry_Pt_P_judge_far == True:
        return "Far"
    if geometry_Pt_P_judge_far == "Left":
        return "OutFar"


def G_C_cut(I1, I2: Camera):
    TE1 = f"{G_C_cut.__name__}: I1 is not displayable"
    TE2 = f"{G_C_cut.__name__}: Incorrect type of I2"
    if not geometry.isG(I1):
        raise TypeError(TE1)
    if not isC(I2):
        raise TypeError(TE2)
    dispmode = I1.dispmode
    if dispmode == "V":
        O = geometry.V_P_cut(geometry.V_P_cut(I1, I2.near_P, "Left"), I2.far_P, "Right")
        return O
    elif dispmode == "P":
        O = [
            G_C_cut(I1.V1, I2),
            G_C_cut(I1.V2, I2),
            G_C_cut(I1.V3, I2),
            G_C_cut(I1.V4, I2),
            geometry.P_P_cut(I1, I2.near_P, "Left"),
            geometry.P_P_cut(I1, I2.far_P, "Right"),
        ]
        return O


def G_pro(I1, I2: Camera):
    TE1 = f"{G_pro.__name__}: I1 is not displayable"
    TE2 = f"{G_pro.__name__}: Incorrect type of I2"
    if not isC(I2):
        raise TypeError(TE2)
    if not geometry.isG(I1):
        raise TypeError(TE1)
    dispmode = I1.dispmode
    rel_x = I2.near_X.D
    rel_y = I2.near_Y.D
    F1 = lambda I : tensor.vec_dot(I, rel_x) / tensor.vec_mod(rel_x) ** 2
    F2 = lambda I : tensor.vec_dot(I, rel_y) / tensor.vec_mod(rel_y) ** 2
    if G_C_cut(I1, I2) == None:
        return
    else:
        J1 = G_C_cut(I1, I2)
    if dispmode == "V":
        if I2.mode == "persp":
            light1 = geometry.Pt_V(J1.Pt1, I2.eye.P)
            light2 = geometry.Pt_V(J1.Pt2, I2.eye.P)
        else:
            light1 = geometry.Vector(I2.near_V.D, J1.Pt1)
            light2 = geometry.Vector(I2.near_V.D, J1.Pt2)
        rel_p1 = tensor.ten_m(geometry.L_P_int(light1, I2.near_P), I2.near_orig, 1)
        rel_p2 = tensor.ten_m(geometry.L_P_int(light2, I2.near_P), I2.near_orig, 1)
        O = ((F1(rel_p1),F2(rel_p1)),(F1(rel_p2),F2(rel_p2)))
        return O
    if dispmode == "P":
        O = [G_pro(J1[v]) for v in range(len(J1))]
        return tuple(O)


def disp(I1, I2: Camera, I3: tkinter.Canvas, I4: int, I5: int, *args, **kwargs):
    TE1 = f"{disp.__name__}: I1 is not displayable"
    TE2 = f"{disp.__name__}: Incorrect type of I2"
    TE3 = f"{disp.__name__}: Incorrect type of I3"
    TE4 = f"{disp.__name__}: Incorrect type of width"
    TE5 = f"{disp.__name__}: Incorrect type of height"
    if not isC(I2):
        raise TypeError(TE2)
    if type(I3) != tkinter.Canvas:
        raise TypeError(TE3)
    if not isinstance(I4, (int, float)):
        raise TypeError(TE4)
    if not isinstance(I5, (int, float)):
        raise TypeError(TE5)
    J4 = int(tensor.sca_rng_format(I4, [[0, 1]]))
    J5 = int(tensor.sca_rng_format(I5, [[0, 1]]))
    if not geometry.isG(I1):
        raise TypeError(TE1)
    dispmode = I1.dispmode
    F1 = lambda I: J4 / 4 + J4 / 4 * I
    F2 = lambda I: J5 / 4 - J5 / 4 * I
    if dispmode == "V":
        O = G_pro(I1, I2)
        result = I3.create_line(F1(O[0][0]), F2(O[0][1]), F1(O[1][0]), F2(O[1][1]), *args, **kwargs)
        return result