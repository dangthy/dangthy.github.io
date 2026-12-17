#!/bin/bash
# cow_highschool: La vache affiche les carrés 1, 4, 9, ..., n²

if [ $# -ne 1 ]; then
    echo "Usage: $0 <n>"
    exit 1
fi

n=$1

if [ "$n" -lt 1 ]; then
    echo "n doit être >= 1"
    exit 1
fi

for i in $(seq 1 $n); do
    carre=$((i * i))
    cowsay "$i² = $carre"
    sleep 1
    clear
done
