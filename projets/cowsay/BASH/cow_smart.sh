#!/bin/bash
# smart_cow: La vache résout une opération arithmétique simple
# Usage: ./smart_cow <expression>  ex: ./smart_cow "3+11"
# Les yeux de la vache affichent le résultat (2 chiffres max)

if [ $# -ne 1 ]; then
    echo "Usage: $0 '<expression>'  (ex: $0 '3+11')"
    exit 1
fi

expr_input="$1"

# Calcul du résultat
result=$((expr_input))

if [ -z "$result" ]; then
    cowsay "Expression invalide : $expr_input"
    exit 1
fi

# Extraire les 2 premiers chiffres du résultat pour les yeux
if [ "$result" -lt 0 ]; then
    abs_result=$(( -result ))
else
    abs_result=$result
fi
eye1=$(echo "$abs_result" | cut -c1)
eye2=$(echo "$abs_result" | cut -c2)

# Si le résultat est un seul chiffre, -
[ -z "$eye2" ] && eye2="-"


cowsay -e "${eye1}${eye2}" "$expr_input = $result"
