#!/bin/sh
set -eu
cd "$(dirname "$0")"
clang++ -O3 -mcpu=native -std=c++17 -pthread full.cpp -lz -o "full_compare.new.$$"
mv "full_compare.new.$$" full_compare
python3 bounds.py >/dev/null
exec ./full_compare tables "${1:-4}" all
