#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
container=
cleanup() {
    if [[ -n "$container" ]]; then docker rm -fv "$container" >/dev/null; fi
    rm -rf "$work"
}
trap cleanup EXIT
python3 image.py "$work"
for mode in missing present cross; do
    for app in gw lb; do
        echo "=== $app $mode ==="
        if [[ $app == gw ]]; then
            container=$(docker run -d --network none -e GRAMPSWEB_TREE=Orchard -e GUNICORN_NUM_WORKERS=1 ghcr.io/gramps-project/grampsweb:26.12.0)
        else
            container=$(docker run -d --network none -e LINEAGEBOX_SETUP=done ghcr.io/mutilator/lineagebox:1.16.2 serve --host 127.0.0.1 --port 8000)
        fi
        if [[ $mode == cross ]]; then
            src=gw
            if [[ $app == gw ]]; then src=lb; fi
            docker cp "$work/$src.ged" "$container:/tmp/orchard.ged"
        else
            docker cp orchard.ged "$container:/tmp/"
        fi
        if [[ $mode == present ]]; then
            docker cp "$work/media" "$container:/tmp/"
            if [[ $app == lb ]]; then
                docker exec "$container" mkdir -p /photos/local
                docker cp "$work/media" "$container:/photos/local/"
            fi
        fi
        docker exec -i "$container" python - "$app" <compare.py
        if [[ $mode == missing ]]; then
            docker cp "$container:/tmp/transfer.ged" "$work/$app.ged"
        fi
        docker rm -fv "$container" >/dev/null
        container=
    done
done
