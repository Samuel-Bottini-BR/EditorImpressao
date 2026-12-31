#!/bin/sh
# Virou um comando do rodar.py em 26/12 (os caminhos ficam só em lugares.py). Uso: variantes.sh <as mesmas opções>
exec python "$(dirname "$0")/rodar.py" variantes "$@"
