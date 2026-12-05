# Mineserver3D v1.0.0.20261205_beta Made by Mineserver

import tkinter
import math

import lib.tensor as tensor
import lib.quaternion as quaternion
import lib.geometry as geometry
import lib.display as display

Graphics1 = [
    geometry.Vector([2, 0, 0], [-1, 1, 1]),
    geometry.Vector([2, 0, 0], [-1, -1, 1]),
    geometry.Vector([2, 0, 0], [-1, -1, -1]),
    geometry.Vector([2, 0, 0], [-1, 1, -1]),
    geometry.Vector([0, 2, 0], [1, -1, 1]),
    geometry.Vector([0, 2, 0], [-1, -1, 1]),
    geometry.Vector([0, 2, 0], [-1, -1, -1]),
    geometry.Vector([0, 2, 0], [1, -1, -1]),
    geometry.Vector([0, 0, 2], [1, 1, -1]),
    geometry.Vector([0, 0, 2], [-1, 1, -1]),
    geometry.Vector([0, 0, 2], [-1, -1, -1]),
    geometry.Vector([0, 0, 2], [1, -1, -1]),
]

G = Graphics1


GUI = tkinter.Tk()
GUI.withdraw()


"""
Camera
"""
test_Camera = display.Camera(
    mode="persp",
    fov=math.pi / 3,
    aspect=GUI.maxsize()[0] / GUI.maxsize()[1],
    near=0.05,
    far=100,
    eye=geometry.Vector([-2, -1.5, -2.5], [4, 3, 5]),
    D=geometry.Vector([0, 0, 1], [4, 3, 5]),
)


"""
Tk
"""
GUI.title("Mineserver3D")
GUI.iconbitmap("logo.ico")
GUI.geometry(
    str(int(GUI.maxsize()[0] / 2))
    + "x"
    + str(int(GUI.maxsize()[1] / 2))
    + "+"
    + str(int(GUI.maxsize()[0] / 4))
    + "+"
    + str(int(GUI.maxsize()[1] / 4))
)
GUI.resizable(width=False, height=False)
GUI.config(bg="#3D3D3D")


"""
Canvas
"""
Brush = tkinter.Canvas(
    GUI, width=GUI.maxsize()[0], height=GUI.maxsize()[1], bg="#000000"
)
Brush.pack()

display_disp = display.disp
for v in range(len(G)):
    display_disp(
        G[v],
        test_Camera,
        Brush,
        GUI.maxsize()[0],
        GUI.maxsize()[1],
        fill="#FF0000",
        width=0.1,tags="Cube")


GUI.deiconify()
GUI.mainloop()
