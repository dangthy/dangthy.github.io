#!/bin/bash
# cow_college: La vache affiche les nombres de Fibonacci inférieurs à n

if [ $# -ne 1 ]; then
    echo "Usage: $0 <n>"
    exit 1
fi

n=$1

if [ "$n" -le 1 ]; then
    echo "n doit être > 1"
    exit 1
fi

a=0
b=1

while [ "$a" -lt "$n" ]; do
    cowsay "Fibonacci: $a"
    sleep 1
    tmp=$((a + b))
    a=$b
    b=$tmp
    clear
done
