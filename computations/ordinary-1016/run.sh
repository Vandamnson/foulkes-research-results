#!/bin/sh
set -eu
cd "$(dirname "$0")"
workers="${1:-6}"
old="../ordinary-1015/full/tables"
clang++ -O3 -mcpu=native -std=c++17 -pthread precursors.cpp -lz -o precursors.new
mv precursors.new precursors
clang++ -O3 -mcpu=native -std=c++17 -pthread -isystem /opt/homebrew/include -L/opt/homebrew/lib stream.cpp -lgmpxx -lgmp -lcrypto -lz -o stream.new
mv stream.new stream
python3 controls.py bounds > bounds.txt
python3 controls.py controls 15 > controls15.txt
python3 controls.py controls 16 > controls16.txt
./precursors tables "$workers" 9
python3 controls.py precursors > precursor-checks.txt
./stream 15 "$old" replay "$workers" replay > replay.log
./stream 15 "$old" replay "$workers" audit-replay > audited-replay.txt
./stream 16 "$old" streamed "$workers" run
python3 verify_manifest.py streamed/blocks.txt > manifest-check.txt
./stream 16 "$old" streamed 2 recheck > hash-replay.txt
./stream 16 "$old" streamed 1 determinant > determinant-check.txt
