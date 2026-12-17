#!/bin/bash
# cow_kindergarten: La vache compte de 1 à 10 avec des pauses
clear
for i in $(seq 1 10); do
    cowsay "J'apprends à compter... $i !"
    sleep 1
    clear
done
cowsay -T U "C'est fini"
