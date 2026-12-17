#!/bin/bash
# crazy_cow: La vache folle qui a un nombre en tête — devine-le !
# Usage: ./crazy_cow
# La vache pense à un nombre entre 1 et 100.
# Les yeux changent selon la distance de ta réponse :
#   très loin  → -- (sleepy)
#   proche     → @@ (paranoid)
#   très proche→ ** (stoned)
#   correct    → OO (wired) + fête !

secret=$(( RANDOM % 100 + 1 ))
essais=0
max_essais=10

cowsay -e ".." "Je pense à un nombre entre 1 et 100... peux-tu deviner ? (${max_essais} essais max)"
echo ""

while [ "$essais" -lt "$max_essais" ]; do
    printf "Essai $(( essais + 1 ))/${max_essais} → ton nombre : "
    read guess

    # Vérifier que l'entrée est un entier
    # -q : ne rien afficher, juste tester
    # -E : autorise + et ? dans le regex
    # ^-?[0-9]+$ : entier valide
    if ! echo "$guess" | grep -qE '^-?[0-9]+$'; then
        cowsay -e "??" "Ce n'est pas un nombre valide, réessaie !"
        continue
    fi

    essais=$(( essais + 1 ))
    diff=$(( guess - secret ))
    if [ "$diff" -lt 0 ]; then
        abs_diff=$(( -diff ))
    else
        abs_diff=$diff
    fi

    if [ "$abs_diff" -eq 0 ]; then
        echo ""
        cowsay -e "OO" -T "U " "BRAVO ! C'était bien ${secret} ! Trouvé en ${essais} essai(s) !"
        echo ""
        if [ "$essais" -eq 1 ]; then
            cowsay -f tux "Incroyable... es-tu une vache toi aussi ?!"
        elif [ "$essais" -le 3 ]; then
            cowsay -f stegosaurus "Impressionnant ! Tu es vraiment fort !"
        else
            cowsay "Bien joué ! Continue à t'entraîner !"
        fi
        exit 0
    fi

    # Choisir les yeux selon la distance
    if [ "$abs_diff" -le 3 ]; then
        yeux="**"
        hint="BRÛLANT"
    elif [ "$abs_diff" -le 10 ]; then
        yeux="@@"
        hint="Chaud !"
    elif [ "$abs_diff" -le 25 ]; then
        yeux="oo"
        hint="Tiède..."
    else
        yeux="--"
        hint="Froid !"
    fi

    if [ "$guess" -lt "$secret" ]; then
        direction="C'est plus grand ! ($hint)"
    else
        direction="C'est plus petit ! ($hint)"
    fi

    cowsay -e "$yeux" "$direction"
    echo ""

    restants=$(( max_essais - essais ))
    if [ "$restants" -eq 2 ]; then
        cowsay -e "@@" "Attention... plus que ${restants} essais !"
        echo ""
    fi
done

echo ""
cowsay -e "xx" -T "U " "PERDU ! C'était ${secret}... La vache est déçue !"
cowsay -d "Je vais me coucher... meuhhh..."
exit 1
