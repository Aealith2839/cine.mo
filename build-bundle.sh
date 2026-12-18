#!/bin/sh
# Build a single-file bundle, Cine.mo.flatpak, that can be shared
# and installed with:  flatpak install --user Cine.mo.flatpak
# The GNOME 51 runtime is fetched from Flathub when the bundle is installed.
set -eu
cd "$(dirname "$0")"

APP=io.github.aealith2839.CineMo
OUT="Cine.mo.flatpak"

for tool in flatpak flatpak-builder git; do
    command -v "$tool" >/dev/null || { echo "Missing: $tool (sudo apt install flatpak flatpak-builder git)"; exit 1; }
done

flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
git submodule update --init

flatpak-builder --user --force-clean --install-deps-from=flathub \
    --repo=build-aux/flatpak/_repo build-aux/flatpak/_build build-aux/flatpak/$APP.json

flatpak build-bundle \
    --runtime-repo=https://dl.flathub.org/repo/flathub.flatpakrepo \
    build-aux/flatpak/_repo "$OUT" $APP

echo
echo "Created $OUT"
echo "Install with: flatpak install --user $OUT"
