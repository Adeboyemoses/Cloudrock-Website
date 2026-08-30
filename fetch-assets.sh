#!/usr/bin/env bash
# ---------------------------------------------------------------
# Cloudrock - pull the generated photography and hero film into ./assets
#     bash fetch-assets.sh
# ---------------------------------------------------------------
set -euo pipefail
BASE="https://d8j0ntlcm91z4.cloudfront.net/user_3IYChrLEOw1reeW33EZHHh6ierJ"
cd "$(dirname "$0")"
mkdir -p assets

get () { echo "  $2"; curl -fSL --retry 3 -o "assets/$2" "$BASE/$1"; }

get "hf_20260830_145955_9ee26733-04b2-4dc7-9266-46a094802cd7.mp4"          "hero-film.mp4"
get "hf_20260830_150016_187f9e68-d91a-4467-af92-24032886ebca_min.webp"     "office.webp"
get "hf_20260830_150016_2ceaff1f-c65b-4316-965f-e12395be5408_min.webp"     "manufacturing.webp"
get "hf_20260830_150015_7c8cf1d5-e133-42ea-98ed-232ed8b7847d_min.webp"     "retail.webp"
get "hf_20260830_150016_a44d5ec9-41a8-4248-af28-1af367929901_min.webp"     "hospitality.webp"
get "hf_20260830_150016_d61a5b7c-d6ce-4a43-a074-3e092bceddf8_min.webp"     "logistics.webp"
get "hf_20260830_150016_2ff5671f-5bc8-4053-9bfb-3f01343b37ec_min.webp"     "team.webp"
get "hf_20260830_150016_af6f8fff-6ebb-4562-b25d-f804c7e3a4eb_min.webp"     "dashboard.webp"

echo
ls -lh assets

cat <<'NOTE'

Recommended: compress the hero film before launch. It plays as a quiet loop
behind the hero still, so it should be small.

  ffmpeg -i assets/hero-film.mp4 -vf scale=1280:-2 -c:v libx264 -crf 27 \
         -preset slow -an -movflags +faststart assets/h.tmp.mp4 \
    && mv assets/h.tmp.mp4 assets/hero-film.mp4

Replace any of the .webp files with real photography of your own work using the
same filenames. Nothing else needs to change.
NOTE
