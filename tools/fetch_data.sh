#!/usr/bin/env bash
# Download the Natural Earth GeoJSON files that tools/build.py needs (public domain).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data
base=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson
for f in ne_10m_admin_1_states_provinces ne_50m_admin_0_countries ne_10m_rivers_lake_centerlines ne_50m_lakes; do
  echo "downloading $f"
  curl -sSfL -o "data/$f.geojson" "$base/$f.geojson"
done
