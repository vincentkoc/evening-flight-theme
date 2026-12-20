#!/usr/bin/env bash
# Copy only the two theme payloads; leave the current desktop untouched.
set -euo pipefail
cd -- "$(dirname -- "$0")"
themes="${HOME:?}/.config/omarchy/themes"
mkdir -p -- "$themes"
for name in evening-flight-day evening-flight-night; do
  if [[ -e "$themes/$name" || -L "$themes/$name" ]]; then
    printf 'Already exists: %s/%s. Move the existing theme aside first.\n' "$themes" "$name" >&2
    exit 1
  fi
done
stage=$(mktemp -d "$themes/.flight.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
for phase in day night; do
  src=.
  [[ $phase == night ]] && src=night
  dest="$stage/evening-flight-$phase"
  mkdir "$dest"
  cp -R -- "$src"/{backgrounds,colors.toml,shell.toml,preview.png,kite.png} LICENSE-Omarchy.txt "$dest/"
  for kind in loops intros; do
    comp=("$dest/backgrounds/$kind/"*.mp4)
    [[ -s ${comp[0]} ]] || { echo "Missing $phase $kind" >&2; exit 1; }
  done
done
for phase in day night; do
  name="evening-flight-$phase"
  mv -Tn -- "$stage/$name" "$themes/$name"
  [[ ! -e "$stage/$name" ]] || { echo "Could not install $name" >&2; exit 1; }
done
printf '%s\n' 'Installed. Select one:' '  omarchy theme set evening-flight-day' '  omarchy theme set evening-flight-night'
