from rhombus import *

n = Noise(-5, amplitudes=[1.0])

hills_heightmap = n.sample(y_scale=0)

distance = coords.distance_to_point((0, 0, 0), "euclidean")

heightmap = Density(-0.2) if distance <= 200 else hills_heightmap

FINAL_DESTINY = maps.extrude_heightmap(heightmap, (-1.2, 1.2), (5, 24))
