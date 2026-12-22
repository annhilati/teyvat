import shutil
import zipfile
import yaml
from pathlib import Path
from string import Template
from beet import Context, DataPack, TextFile
from beet.contrib.worldgen import (
    WorldgenDensityFunction,
    WorldgenNoise,
    WorldgenBiome,
    WorldgenBiomeTag,
    WorldgenConfiguredCarver,
    WorldgenConfiguredFeature,
    WorldgenNoiseSettings,
    WorldgenPlacedFeature,
    Dimension,
    DimensionType
)

from terrain import build_terrain


ROOT = Path(__file__).parent
BUILD = ROOT / "build"
SOURCE = ROOT / "src"
WRAPPER = ROOT / "wrapper"


def beet_default(ctx: Context):

    Teyvat = DataPack(path=SOURCE, extend_namespace=[
        WorldgenDensityFunction,
        WorldgenNoise,
        WorldgenBiome,
        WorldgenBiomeTag,
        WorldgenConfiguredCarver,
        WorldgenConfiguredFeature,
        WorldgenNoiseSettings,
        WorldgenPlacedFeature,
        Dimension,
        DimensionType
    ], extend_extra={"LICENSE": TextFile})
    Teyvat.name = "Teyvat"

    build_terrain(Teyvat)

    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True, exist_ok=True)


    with open(ROOT / "meta.yaml") as f:
        metadata: dict = yaml.load(f, Loader=yaml.SafeLoader)

    Teyvat.name += f"-{metadata["version"]}"
    Teyvat.save(BUILD)
    Teyvat.save(BUILD, zipped=True)


    with (
        zipfile.ZipFile(BUILD / (Teyvat.name + ".zip"), "r") as datapackbuild,
        zipfile.ZipFile(BUILD / (Teyvat.name + ".jar"), "w", compression=zipfile.ZIP_DEFLATED) as modbuild
        ):

        for item in datapackbuild.infolist():
            modbuild.writestr(item, datapackbuild.read(item.filename))

        for file in WRAPPER.rglob("*"):
            if file.is_file():
                rel_path = file.relative_to(WRAPPER).as_posix()
                template = file.read_text(encoding="utf-8")
                rendered = Template(template).safe_substitute(metadata | {
                    "id": "_".join(Teyvat.name.lower().split("-")[:-1]),
                    "name": " ".join(Teyvat.name.split("-")[:-1]),
                    "description": Teyvat.mcmeta.data["pack"]["description"][0]["text"].replace("*", ""), # TODO: Formatting-wise this is very unsafe
                })
                modbuild.writestr(rel_path, rendered.encode("utf-8"))