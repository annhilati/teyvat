from rhombus import *

import math as pymath


@macro
def glacier_pattern():
    """2-dimensional density function. Where it is 1, a block shall be placed, where it is 0, it shall not.
    
    [Reference Image](https://x.com/AppleNButter/status/2082441891921166491)
    """

    quality_scale = 64
    quality_noise = Noise(-pymath.log2(quality_scale), [1])

    cell_scale = 16
    cell_value = noises.cellular_noise(scale=cell_scale, mode="value", cell_value_mask=quality_noise.sample(), key="glacier")

    cell_missing_threshold = -0.3
    if cell_value < cell_missing_threshold:
        return Density(0)

    erosion = spline(cell_value, [
        (cell_missing_threshold, 1/8 * cell_scale, 1),
        (0.8, 0, 0)
    ])
    # Number of blocks, that the cell is smaller at the edge

    edge_distance = noises.cellular_noise(scale=cell_scale, mode="edge_distance", key="glacier")

    if edge_distance > erosion:
        return Density(1)
    else:
        return Density(0)