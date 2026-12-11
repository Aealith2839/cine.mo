# Cine.mo (Cine Minus One)

A fork of [Cine](https://github.com/diegopvlk/Cine) 1.9.3 by Diego Povliuk, modified by Eric B. (December 2026).
Licensed under GPL-3.0-or-later, like the original. No warranty.

## Differences from Cine

- Fewer buttons in the control bar; audio, subtitles and playlist grouped on the right
- 370x610 welcome window, GNOME dark grey, accent-coloured buttons
- New 370x370 About window
- `Ctrl+1` / `Ctrl+2`: window at 1:1 or 1:2 of the video size

## Build on Debian 13 (Flatpak)

    ./build-debian.sh
    flatpak run io.github.aealith2839.CineMo

Debian 13 ships libadwaita 1.7; this code needs 1.8 or later, hence Flatpak.
