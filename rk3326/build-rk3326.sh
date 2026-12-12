#!/bin/sh
set -eu

revision=484456818393505dd4367e6e4c116c573c04a1ec
digest=2c00d52864e1ae4b0eb3335de89f29b1a8ebfe173c9e6910b302e379e92594a8
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
build_dir=${1:-./mame2010-rk3326-build}
jobs=${JOBS:-3}

test "$(uname -m)" = aarch64 || {
    echo "Run in an ARM64 Linux build environment." >&2
    exit 1
}
mkdir "$build_dir"
cd "$build_dir"
curl -fLsS --retry 2 "https://codeload.github.com/libretro/mame2010-libretro/tar.gz/$revision" -o mame2010.tar.gz
printf '%s  %s\n' "$digest" mame2010.tar.gz | sha256sum -c -
tar -xzf mame2010.tar.gz
cd "mame2010-libretro-$revision"
patch -p1 < "$here/mame2010-rk3326.patch"
make -j"$jobs" LITE=1 PTR64=1 ARM_ENABLED=1 LCPU=arm64 FORCE_DRC_C_BACKEND=1 ARCHOPTS=-mcpu=cortex-a35 OPTIMIZE=3
readelf -h mame2010_libretro.so
cp mame2010_libretro.so ../mame2010_rk3326_libretro.so
