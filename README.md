<p align="center">
  <img src="data/icons/hicolor/scalable/apps/io.github.aealith2839.CineMo.svg" width="128" alt="Cine.mo icon">
</p>

<h1 align="center">cine.mo</h1>

---

Cine.mo, a.k.a. Cine Minus One, is a lighter fork of [Cine](https://github.com/diegopvlk/Cine), the powerful yet beautiful video player by Diego Povliuk.

## Screenshots

<p align="center">
  <img src="screenshots/cine-mo-welcome.png" height="300" alt="Welcome window">
  &nbsp;&nbsp;
  <img src="screenshots/cine-mo-player.png" height="300" alt="Video player with the lighter control bar">
</p>

## What changes from Cine

- Control bar: audio and subtitles moved to the right; volume, loop, shuffle, options and fullscreen buttons hidden
- Smaller welcome window, GNOME dark grey, accent colour
- New About and Details windows
- New shortcuts: `Ctrl+1` / `Ctrl+2` (window at 1:1 and 1:2 of the video size)

## Project status

Version 0.1.0 is obviously an early release. Since it was largely a test of Claude's capabilities, there is no guarantee that it has a future.

## Features

Same as Cine. Please see the [Cine project](https://github.com/diegopvlk/Cine) for details.

## Origins and inspirations

Cine, my favourite video player on GNOME. I thought I could slightly improve its interface and fix a few details here and there.

## Development approach

The whole project was also a way for me to test Claude's capabilities. Claude wrote the code, and I did everything else.

## Install the prebuilt Flatpak

Download `Cine.mo.flatpak` from the [latest release](https://github.com/Aealith2839/cine.mo/releases/latest), then:

```sh
flatpak install --user Cine.mo.flatpak
flatpak run io.github.aealith2839.CineMo
```

The GNOME 51 runtime is fetched from Flathub during the installation, so the [Flathub remote](https://flathub.org/setup) must be configured.

## Build and install with Flatpak

To build and install the Flatpak locally, from the root of the repository:

```sh
./build-debian.sh
```

This is the same as:

```sh
git submodule update --init
flatpak-builder --user --install --force-clean --install-deps-from=flathub \
  build-aux/flatpak/_build build-aux/flatpak/io.github.aealith2839.CineMo.json
```

Then launch it with:

```sh
flatpak run io.github.aealith2839.CineMo
```

To create a single `.flatpak` file that can be shared, run `./build-bundle.sh`.

## Credits and licensing

The Cine.mo application is distributed under GPL-3.0-or-later, like the original Cine. See [LICENSE](LICENSE) for the complete license text.

The original Cine copyright and license notice is preserved in [LICENSES/Cine-original.txt](LICENSES/Cine-original.txt) to document the repository's origin.

The Cine.mo application icon was created by Aealith2839. License: Creative Commons CC0 1.0 (see [LICENSES/Icon-CC0-1.0.txt](LICENSES/Icon-CC0-1.0.txt)).
