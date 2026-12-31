#!/bin/sh
# Virou um comando do rodar.py em 26/12 (os caminhos ficam só em lugares.py). Uso: comecar2.sh <as mesmas opções>
exec python "$(dirname "$0")/rodar.py" comecar "$@"
