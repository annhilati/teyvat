from rhombus import *

n = Noise(-5, amplitudes=[1.0])

bottom = Density(1 if -64 <= y() < -60 else 0)
top = Density(1 if -0.6 <= n.sample(y_scale=0) < 2 and 64 <= y() < 65 else 0)

FINAL_DESTINY = bottom & top