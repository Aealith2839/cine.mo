<img src="data/icons/hicolor/scalable/apps/io.github.aealith2839.CineMo.svg" width="96" alt="Cine.mo icon">

# cine.mo

Cine.mo, a.k.a. Cine Minus One, is a lighter fork of [Cine](https://github.com/diegopvlk/Cine), the powerful yet beautiful video player by Diego Povliuk.

## Screenshots

<img src="screenshots/cine-mo-player.png" width="100%" alt="Cine.mo video player with the lighter control bar">

<sub>Video: *Sprite Fright* © Blender Foundation | studio.blender.org (CC BY 4.0)</sub>

## What changes from Cine

- Control bar: audio and subtitles moved to the right; volume, loop, shuffle, options and fullscreen buttons hidden
- Smaller welcome window, GNOME dark grey, accent colour
- New shortcuts: `Ctrl+1` / `Ctrl+2` / `Ctrl+3` (window at 1:1, 1:2 and 1:3 of the video size)
- New About and Details windows

## Project status

Version 0.1.x is obviously an early release. It is based on the current version of Cine (1.9.3). It is quite stable (thanks to the original project) but might evolve.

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

To create a single `Cine.mo.flatpak` file that can be shared, run `./build-bundle.sh`.

## Credits and licensing

Cine.mo is a fork of [Cine](https://github.com/diegopvlk/Cine) by Diego Povliuk, based on version 1.9.3. Most of the code, the translations and the Flatpak packaging come from Cine and its contributors; Cine.mo only adds the changes listed above.

The Cine.mo application is distributed under GPL-3.0-or-later, like the original Cine, and comes with no warranty. See [LICENSE](LICENSE) for the complete license text.

The original Cine copyright and license notice is preserved in [LICENSES/Cine-original.txt](LICENSES/Cine-original.txt) to document the repository's origin. Source files inherited from Cine keep their own headers.

`src/mpv.py` is the [python-mpv](https://github.com/jaseg/python-mpv) module by Sebastian Götte, bundled by Cine under its own license (GPL-2.0-or-later or LGPL-2.1-or-later, see the file header). Playback relies on [mpv](https://mpv.io).

The Cine.mo application icon was created by Aealith2839. License: Creative Commons CC0 1.0 (see [LICENSES/Icon-CC0-1.0.txt](LICENSES/Icon-CC0-1.0.txt)).

The screenshot shows *Sprite Fright* © Blender Foundation | [studio.blender.org](https://studio.blender.org), used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
