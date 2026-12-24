#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/vercel-dist"

rm -rf "$out"
mkdir -p \
  "$out/workzenX-research/management_visual_workflows" \
  "$out/product-direction" \
  "$out/enterprise-v3" \
  "$out/prototype"

cp -a "$root/workzenX-research/management_visual_workflows/." "$out/workzenX-research/management_visual_workflows/"
cp -a "$root/product-direction/." "$out/product-direction/"

(
  cd "$root/workzenX-enterprise-frontend-v3"
  if [ ! -d node_modules ]; then npm ci; fi
  npm run build
)
cp -a "$root/workzenX-enterprise-frontend-v3/dist/." "$out/enterprise-v3/"

(
  cd "$root/prototype"
  if [ ! -d node_modules ]; then npm ci; fi
  npm run build:static
)
cp -a "$root/prototype/out/." "$out/prototype/"
