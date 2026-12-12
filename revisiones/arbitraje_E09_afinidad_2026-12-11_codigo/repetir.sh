#!/bin/sh
set -eu
g++ -std=c++17 -O3 -Wall -Wextra -ftrapv contraste.cpp -o comprobar
./comprobar > ejecucion.txt
python3 algebra.py > identidades.txt
python3 nudos.py > nudos.txt
python3 resumen.py > resumen.txt
sha256sum -c SHA256SUMS
