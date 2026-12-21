#!/usr/bin/env bash
# Arranque de producción en Render.
#
# Si DATA_DIR apunta a un disco persistente (por ejemplo /var/data), las dos
# carpetas de archivos subidos se enlazan a ese disco para que no se pierdan
# en cada reinicio o despliegue. Sin DATA_DIR se comporta como antes.
set -euo pipefail

cd "$(dirname "$0")/.."

enlazar() {
  local local_dir="$1" destino="$2"
  mkdir -p "$destino"
  if [ -L "$local_dir" ]; then
    return 0
  fi
  if [ -d "$local_dir" ]; then
    # Conserva lo que ya hubiera en la instancia sin pisar lo del disco
    cp -rn "$local_dir"/. "$destino"/ 2>/dev/null || true
    rm -rf "${local_dir:?}"
  fi
  mkdir -p "$(dirname "$local_dir")"
  ln -s "$destino" "$local_dir"
}

if [ -n "${DATA_DIR:-}" ]; then
  enlazar "app/static/uploads" "$DATA_DIR/static_uploads"
  enlazar "uploads" "$DATA_DIR/uploads"
  echo "Archivos subidos en disco persistente: $DATA_DIR"
fi

exec gunicorn "app:create_app('production')"
