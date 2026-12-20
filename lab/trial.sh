#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp orchard.ged "$work/"
if [[ ${1:-} == present ]]; then python3 image.py "$work"; fi
flatpak run --unshare=network --nofilesystem=host --nofilesystem=home --filesystem="$work" --env=GRAMPSHOME="$work/profile" --env=LANG=C.UTF-8 org.gramps_project.Gramps -C OrchardTrial -i "$work/orchard.ged" -e "$work/out.ged" -e "$work/out.gramps"
PYTHONOPTIMIZE=0 python3 check.py "$work"
