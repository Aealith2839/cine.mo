#!/bin/sh
# Build and install cine.mo for the current user (Debian 13).
set -eu
cd "$(dirname "$0")"

if ! command -v flatpak-builder >/dev/null || ! command -v flatpak >/dev/null || ! command -v git >/dev/null; then
    sudo apt update
    sudo apt install -y flatpak flatpak-builder git
fi

flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
git submodule update --init

flatpak-builder --user --install --force-clean --install-deps-from=flathub \
    build-aux/flatpak/_build build-aux/flatpak/io.github.aealith2839.CineMo.json

echo
echo "Installed. Run with: flatpak run io.github.aealith2839.CineMo"
