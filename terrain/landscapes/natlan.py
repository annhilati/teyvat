from rhombus import *
from rhombus.std.math import clamp, spline

continent_noise = Noise(-10, [2, 1, 2, 2, 2, 1, 1, 1, 1])

erosion_noise = Noise(-9, [3.5, 0, 2, 4, 2, 2, 3])

erosion = clamp(noise(erosion_noise, 1.3, 0) - 0.1, min=-1, max=1)

height_map = spline(erosion, [
    (-1,    -1,     0),
    (-0.6,  -0.95,  0),
    (-0.6,  -0.6,   0),
    (-0.2,  -0.55,  0),
    (-0.2,  -0.2,   0),
    ( 0.05, -0.2,   0),
    ( 0.21,  0.2,   0),
    ( 0.6,   0.3,   0),
    ( 0.6,   0.8,   0),
    ( 1,     0.8,   0)
])

FINAL_DENSITY = maps.extrude_heightmap(height_map, (-1, 1), (64, 256))