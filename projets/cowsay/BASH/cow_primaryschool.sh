#!/bin/bash
# cow_primaryschool: La vache compte de 1 à n (n fourni en argument)

if [ $# -ne 1 ]; then
    echo "Usage: $0 <n>"
    exit 1
fi

n=$1

if [ "$n" -lt 1 ]; then
    echo "n doit être >= 1"
    exit 1
fi
clear
for i in $(seq 1 $n); do
    cowsay "Comptage : $i"
    sleep 1
    clear
done
cowsay -T UU "Fini"
