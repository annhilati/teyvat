from beet import Context
from beet.contrib.worldgen import WorldgenNoiseSettings, Dimension
import yaml
import rhombus

from terrain.landscapes.natlan import FINAL_DENSITY as natlan_terrain
from terrain.landscapes.plane_of_euthymia import FINAL_DENSITY as plane_of_euthymia_terrain
from terrain.landscapes.primordial_sea import FINAL_DENSITY as primordial_sea_terrain

def beet_default(ctx: Context):
    data = ctx.data

    # Fill surface_rule with external yaml file
    with open("./pack/data/teyvat/worldgen/noise_settings/surface_rules.yml", "r", encoding="utf-8") as f:
        data[WorldgenNoiseSettings]["teyvat:teyvat"].data["surface_rule"] = yaml.load(f, Loader=yaml.SafeLoader)

    # Fill biomes with external yaml file
    with open("./pack/data/teyvat/dimension/biomes.yml", "r", encoding="utf-8") as f:
        data[Dimension]["teyvat:teyvat"].data["generator"]["biome_source"]["biomes"] = yaml.load(f, Loader=yaml.SafeLoader)

    natlan_terrain.implement(ctx.data, "teyvat:natlan_terrain")
    plane_of_euthymia_terrain.implement(ctx.data, "teyvat:plane_of_euthymia_final_destiny")
    primordial_sea_terrain.implement(ctx.data, "teyvat:primordial_sea_final_destiny")

if __name__ == "__main__":
    
    rhombus.preview.serve(("teyvat:natlan_terrain", natlan_terrain))