import beet
import rhombus

rhombus.rho.set_version(minecraft="26.4")

from . import (
    natlan,
    plane_of_euthymia,
    primordial_sea,
)


def build_terrain(dp: beet.DataPack):

    natlan           .FINAL_DENSITY.implement(dp)
    plane_of_euthymia.FINAL_DENSITY.implement(dp)
    primordial_sea   .FINAL_DENSITY.implement(dp)