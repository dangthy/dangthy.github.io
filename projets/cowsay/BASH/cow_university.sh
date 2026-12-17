#!/bin/bash
# cow_university: La vache affiche les nombres premiers inférieurs à n

if [ $# -ne 1 ]; then
    echo "Usage: $0 <n>"
    exit 1
fi

n=$1

is_prime() {
    local num=$1
    if [ "$num" -lt 2 ]; then
        return 1
    fi
    if [ "$num" -eq 2 ]; then
        return 0
    fi
    if [ $(( num % 2 )) -eq 0 ]; then
        return 1
    fi
    local i=3
    while [ $((i * i)) -le "$num" ]; do  # test des diviseurs impairs jusqu'à √num
        if [ $(( num % i )) -eq 0 ]; then
            return 1
        fi
        i=$((i + 2))
    done
    return 0
}
clear
for i in $(seq 2 $((n - 1))); do
    if is_prime "$i"; then
        cowsay "Nombre premier : $i"
        sleep 1
	clear
    fi
done
