#!/bin/bash
set -e

echo "Vérification des chemins de fichiers et dossiers..."

invalid_paths=$(ls -R 2> /dev/null \
    | sed 's/^\.\///; s/:$//' \
    | grep "[A-Za-z0-9._-]" \
    | grep -vE '^([A-Za-z0-9&._-]+/)*[A-Za-z0-9.&_-]+(\.[A-Za-z0-9_-]+)*$' || true)

if [ -n "$invalid_paths" ]; then
    echo "Chemins invalides détectés :"
    echo "$invalid_paths"
    exit 1
fi

echo "Tous les chemins sont valides !"