from rhombus import *

n = Noise(-5, amplitudes=[1.0])

bottom = when(y()).atleast_but_less(-64, -60).then(1).otherwise(0)
top = when(y()).atleast_but_less(64, 65)\
    .then(when(n(y_scale=0)).atleast_but_less(-0.6, 2)\
        .then(1)\
        .otherwise(0))\
    .otherwise(0)

FINAL_DESTINY = bottom & top