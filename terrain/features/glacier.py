from rhombus import *

import math as pymath


@macro
def glacier_pattern():
    """2-dimensional density function. Where it is 1, a block shall be placed, where it is 0, it shall not.
    
    [Reference Image](https://x.com/AppleNButter/status/2082441891921166491)
    """

    quality_noise = Noise(-6, [1]).sample(xz_scale=1.4)

    cell_scale = 18
    cell_quality = noises.cellular_noise(
        scale=cell_scale,
        jitter=0.8,
        mode="value",
        cell_value_mask=quality_noise,
        key="glacier"
    )

    cell_missing_threshold = -0.40
    if cell_quality < cell_missing_threshold: # TODO: If this could be done without a cell value noise it would massively save performance
        return Density(0)
    
    else:
        erosion = spline(quality_noise, [
            (cell_missing_threshold, 1/9 * cell_scale, 0),
            (0.45,                   0,               -1)
        ])
        # Number of blocks, that the cell should be smaller at the edge

        edge_distance = noises.cellular_noise(
            scale=cell_scale, 
            jitter=0.8,
            mode="fast_edge_distance",
            normalize=False,
            key="glacier"
        )

        if edge_distance > erosion:
            return Density(1)
        else:
            return Density(0)


if __name__ == "__main__":
    # print(glacier_pattern().info())
    preview.serve(glacier_pattern().named("main"), watch_path=__file__)