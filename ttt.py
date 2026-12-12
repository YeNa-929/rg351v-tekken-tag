"""Check Tekken Tag ROMs and build a Namco System 12 core with ROCKNIX."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

MAME_REV = "5f5a07748ce5c239c4118463ce8e6473743d4859"
DRIVER = "src/mame/namco/namcos12.cpp"
PACKAGE = Path("projects/ROCKNIX/packages/emulators/libretro")
CORE = "namcos12_libretro.so"
ROMS = {
    "teg2verc1.2e": (0x200000, 0xc6da0717, "9e01ae64710d85eb9899d6fa6fd0a2152aee8c11"),
    "teg2verc1.2j": (0x200000, 0x25a1d2ff, "529a11a1bbb8655534d7ec371f1c09e9e387ed11"),
    "teg1_rom0e.ic9": (0x800000, 0xc962a373, "d662dbd89ef62c5ac3150a018fc2d35ef2ee94ac"),
    "teg1_rom0o.ic13": (0x800000, 0xbadb7dcf, "8c0bf7f6351c5a2a0996df371a901cf90c68cd8c"),
    "teg1_rom1e.ic10": (0x800000, 0xb3d56124, "4df20c74ba63f7362caf15e9b8949fab655704fb"),
    "teg1_rom1o.ic14": (0x800000, 0x2434ceb6, "f19f1599acbd6fd48793a2ee5a500ca817d9df56"),
    "teg1_rom2e.ic11": (0x800000, 0x6e5c3428, "e3cdb60a4445406877b2e273385f34bfb0974220"),
    "teg1_rom2o.ic15": (0x800000, 0x21ce9dfa, "f27e8210ee236c327aa3e1ce4dd408abc6580a1b"),
    "flel.ic4": (0x200000, 0x88b3823c, "6f31acb642c57daccbfdb87b790037e261c8c73c"),
    "fleu.ic5": (0x200000, 0x36df0867, "6bec8560ad4c122dc909daa83aa9089ba5b281f7"),
    "flol.ic6": (0x200000, 0x03a76765, "ae35ae28375f2a3e52d72b77ec09750c326cc269"),
    "flou.ic7": (0x200000, 0x6d6947d1, "2f307bc4070fadb510c0473bc91d917b2d845ca5"),
    "teg1.11s": (0x080000, 0x67d0c469, "da164702fc21b9f46a9e32c89e7b1d36070ddf79"),
    "teg1_wave0.ic1": (0x800000, 0x4bd99104, "f76b0576cc28fe49d3c1c402988b933933e52e15"),
    "teg1_wave1.ic12": (0x800000, 0xdbc74fff, "601b7e7361ea744b34e3fa1fc39d88641de7f4c6"),
}


def check_rom(path):
    if path.name != "tektagt.zip":
        raise ValueError("Expected the parent set named tektagt.zip.")
    missing = ROMS.copy()
    with zipfile.ZipFile(path) as archive:
        for entry in archive.infolist():
            name = entry.filename.rsplit("/", 1)[-1].lower()
            expected = missing.get(name)
            if expected is None or (entry.file_size, entry.CRC) != expected[:2]:
                continue
            with archive.open(entry) as stream:
                digest = hashlib.file_digest(stream, "sha1").hexdigest()
            if digest == expected[2]:
                del missing[name]
    if missing:
        raise ValueError("Missing or mismatched ROMs: " + ", ".join(missing))
    print("tektagt.zip: all 15 parent-set ROMs verified.")


def build(root, output):
    if sys.platform != "linux":
        raise ValueError("Building requires the ROCKNIX Linux build environment.")
    source = root / PACKAGE / "mame-lr"
    package = root / PACKAGE / "mame-namcos12-lr"
    recipe = (source / "package.mk").read_text()
    if f'PKG_VERSION="{MAME_REV}"' not in recipe:
        raise ValueError("Use the ROCKNIX revision listed in README.md.")
    changes = (
        ('PKG_NAME="mame-lr"', 'PKG_NAME="mame-namcos12-lr"'),
        ("SUBTARGET=mame", f"SUBTARGET=namcos12 SOURCES={DRIVER}"),
        ("mame_libretro.so", CORE),
    )
    for old, new in changes:
        if old not in recipe:
            raise ValueError(f"Unexpected ROCKNIX recipe: {old}")
        recipe = recipe.replace(old, new)
    package.mkdir()  # Never overwrite an existing package.
    try:
        shutil.copytree(source, package, dirs_exist_ok=True)
        (package / "package.mk").write_text(recipe)
        env = dict(os.environ, PROJECT="ROCKNIX", DEVICE="RK3326", ARCH="aarch64", BUILD_DIR=str(root))
        subprocess.run(["./scripts/build", package.name], cwd=root, env=env, check=True)
        candidates = sorted(set(root.glob(f"build.*/build/{package.name}-{MAME_REV}/{CORE}")))
        if len(candidates) != 1:
            raise ValueError(f"Expected one built core, found {len(candidates)}.")
        core = candidates[0]
        with core.open("rb") as stream:
            header = stream.read(20)
        if header[:6] != b"\x7fELF\x02\x01" or header[16:20] != b"\x03\x00\xb7\x00":
            raise ValueError("The resulting core is not an AArch64 ELF shared object.")
        output.mkdir(parents=True, exist_ok=True)
        shutil.copy2(core, output / CORE)
        print(output / CORE)
    finally:
        shutil.rmtree(package)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="command", required=True)
    check = actions.add_parser("check", help="verify the parent ZIP without modifying it")
    check.add_argument("rom", type=Path)
    build_parser = actions.add_parser("build", help="build with a local ROCKNIX checkout")
    build_parser.add_argument("rocknix", type=Path)
    build_parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()
    try:
        if args.command == "check":
            check_rom(args.rom)
        else:
            build(args.rocknix.resolve(), args.output.resolve())
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()

