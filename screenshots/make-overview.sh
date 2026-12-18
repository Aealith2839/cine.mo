#!/bin/sh
# Prepare the README screenshots (needs ImageMagick: sudo apt install imagemagick).
#
# Put your two captures here as cine-mo-welcome.png and cine-mo-player.png, then run:
#     ./screenshots/make-overview.sh
#
# Each image is scaled to the same height, given GNOME's rounded window corners
# (skipped if the capture already has transparent corners), and the two are joined
# into cine-mo-overview.png, which is the image shown in the README.
set -eu
cd "$(dirname "$0")"

IM=$(command -v magick || command -v convert) || { echo "ImageMagick is missing."; exit 1; }
HEIGHT=610   # common height in pixels
RADIUS=15    # corner radius of libadwaita windows
GAP=24       # space between the two images

prepare() {
    file=$1
    $IM "$file" +repage -resize "x$HEIGHT" -alpha set +repage "$file.tmp.png"
    if [ "$($IM "$file.tmp.png" -format '%[fx:p{0,0}.a]' info:)" != "0" ]; then
        w=$($IM "$file.tmp.png" -format '%w' info:)
        $IM -size "${w}x$HEIGHT" xc:black -fill white \
            -draw "roundrectangle 0,0 $((w - 1)),$((HEIGHT - 1)) $RADIUS,$RADIUS" \
            "$file.mask.png"
        $IM "$file.tmp.png" "$file.mask.png" -alpha off -compose CopyOpacity -composite "$file.tmp.png"
        rm -f "$file.mask.png"
    fi
    mv "$file.tmp.png" "$file"
}

prepare cine-mo-welcome.png
prepare cine-mo-player.png

$IM -background none cine-mo-welcome.png \( -size "${GAP}x${HEIGHT}" xc:none \) cine-mo-player.png \
    +append +repage cine-mo-overview.png
echo "Done: cine-mo-welcome.png, cine-mo-player.png and cine-mo-overview.png"
