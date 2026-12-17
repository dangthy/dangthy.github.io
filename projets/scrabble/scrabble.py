#!/bin/env python3
# -*- coding: utf-8 -*-
"""
-----------------------------------------------------------------------------
i11_TRAN-Ngoc-Phuong-Anh_DANG-Thi-Hai-Yen_projet.py : CR projet « srabble », groupe IMA01

TRAN Ngoc Phuong Anh
DANG Thi Hai Yen
-----------------------------------------------------------------------------
"""

# IMPORTS ######################################################################

from pathlib import Path  # gestion fichiers
import random             # pour rattraper les tirages aléatoires

# CONSTANTES ###################################################################

TAILLE_PLATEAU = 15  # taille du plateau de jeu

TAILLE_MARGE = 4     # taille marge gauche (qui contient les numéros de ligne)

JOKER = '?'          # jeton joker

# ⚠ pas de variable globales, sauf cas exceptionnel

# PARTIE 1 : LE PLATEAU (Q1-Q6)########################################################

def symetrise_liste(lst):
    """
    Auxilliaire pour Q1 : symétrise en place la liste lst.
    EB : modification de lst.

    >>> essai = [1,2] ; symetrise_liste(essai) ; essai
    [1, 2, 1]
    >>> essai = [1,2,3] ; symetrise_liste(essai) ; essai
    [1, 2, 3, 2, 1]
    """
    copie_lst = list(lst)
    for i in range(2, len(copie_lst)+1):
        lst.append(copie_lst[-i])

#---------Question 1
def init_bonus():
    """
    Initialise le plateau des bonus.
    """
    # Compte-tenu  de  la  double   symétrie  axiale  du  plateau,  on
    # a  7  demi-lignes  dans  le  quart  supérieur  gauche,  puis  la
    # (demi-)ligne centrale,  et finalement  le centre. Tout  le reste
    # s'en déduit par symétrie.
    plt_bonus = [ # quart-supérieur gauche + ligne et colonne centrales
        ['MT', ''  , ''  , 'LD', ''  , ''  , ''  , 'MT'],
        [''  , 'MD', ''  , ''  , ''  , 'LT', ''  , ''],
        [''  , ''  , 'MD', ''  , ''  , ''  , 'LD', ''],
        ['LD', ''  , ''  , 'MD', ''  , ''  , ''  , 'LD'],
        [''  , ''  , ''  , ''  , 'MD', ''  , ''  , ''],
        [''  , 'LT', ''  , ''  , ''  , 'LT', ''  , ''],
        [''  , ''  , 'LD', ''  , ''  , ''  , 'LD', ''],
        ['MT', ''  , ''  , 'LD', ''  , ''  , ''  , 'MD']
    ]
    # On transforme les demi-lignes du plateau en lignes :
    for ligne in plt_bonus:
        symetrise_liste(ligne)
    # On transforme le demi-plateau en plateau :
    symetrise_liste(plt_bonus)
    return plt_bonus

#---------Question 2
def init_jetons():
    """ Initialise le plateau vide pour les jetons """
    plateau = []
    for _ in range(TAILLE_PLATEAU):
        plateau.append([''] * TAILLE_PLATEAU)
    return plateau

#---------Question 3
def affiche_jetons(jetons):
    # 4 est largeur d’un bloc |---| (TAILLE_MARGE = 4)

    # Ligne des numéros de colonnes
    ligne_num = " " * 3
    j = 0
    while j < TAILLE_PLATEAU:
        num = str(j + 1)
        if j < 9:
            num = "0" + num
        espace_gauche = (TAILLE_MARGE - len(num)) // 2
        espace_droite = TAILLE_MARGE - len(num) - espace_gauche
        ligne_num = ligne_num + " " * espace_gauche + num + " " * espace_droite
        j = j + 1
    print(ligne_num)

    # Ligne séparatrice
    sep = " " * 3
    c = 0
    while c < TAILLE_PLATEAU:
        sep = sep + "|---"
        c = c + 1
    sep = sep + "|"
    print(sep)

    # Corps du plateau
    i = 0
    while i < TAILLE_PLATEAU:
        num = str(i + 1)
        if i < 9:
            num = "0" + num
        ligne = num + " |"
        j = 0
        while j < TAILLE_PLATEAU:
            case = jetons[i][j]
            if case == "":
                case = " "
            ligne = ligne + " " + case + " " + "|"
            j = j + 1
        print(ligne)
        print(sep)
        i = i + 1

#---------Question 4
def affiche_bonus_et_jetons(bonus, jetons):
    """
    Affiche le plateau de jeu en conservant la structure bloc=4 de l'utilisateur
    et en intégrant les jetons et bonus.
    """
    # Largeur totale d'un bloc (ex: |---|) (TAILLE_MARGE = 4)

    # --- Ligne des numéros de colonnes
    ligne_num = " " * 3
    j = 0
    while j < TAILLE_PLATEAU:
        num = str(j + 1)
        if j < 9:
            num = "0" + num
        
        # Calcul de l'espacement pour centrer le numéro (2 chars) dans un bloc de 4
        espace_gauche = (TAILLE_MARGE - len(num)) // 2 # (4-2)//2 = 1
        espace_droite = TAILLE_MARGE - len(num) - espace_gauche # 4 - 2 - 1 = 1
        
        # Le contenu du numéro est 4 caractères (ex: ' 01 ')
        ligne_num = ligne_num + " " * espace_gauche + num + " " * espace_droite
        j = j + 1
    print(ligne_num)

    # --- Ligne séparatrice (Structure bloc=4) ---
    sep = " " * 3
    c = 0
    while c < TAILLE_PLATEAU:
        sep = sep + "|---"
        c = c + 1
    sep = sep + "|"
    print(sep)

    # --- Corps du plateau ---
    i = 0
    while i < TAILLE_PLATEAU:
        # Numéro de ligne (Structure bloc=4)
        num = str(i + 1)
        if i < 9:
            num = "0" + num
        # Le numéro de ligne + '|' fait 4 caractères (ex: '01 |')
        ligne = num + " |" 
        
        j = 0
        while j < TAILLE_PLATEAU:
            lettre = jetons[i][j]
            case_bonus = bonus[i][j]
            
            # 1. Détermination du symbole du bonus 
            symbole = " "
            if case_bonus == "MT": #mot compte triple
                symbole = "#"
            elif case_bonus == "MD": #mot compte double
                symbole = "*"
            elif case_bonus == "LT": #lettre compte triple
                symbole = "3"
            elif case_bonus == "LD": #lettre compte double
                symbole = "2"
            
            # 2. Construction de la case (3 caractères : [gauche][milieu][droite])
            # Le contenu total entre les barres verticales doit être 3 caractères.
            case_contenu = [" ", " ", " "]
            
            if lettre != "":
                # Jeton présent: la lettre est au milieu (case_contenu[1])
                case_contenu[1] = lettre       
                if symbole != " ":
                    # Bonus secondaire est à droite (case_contenu[2])
                    case_contenu[2] = symbole  
            else:
                # Seulement Bonus: le symbole est au milieu (case_contenu[1])
                case_contenu[1] = symbole      
            
            contenu_final_3_char = "".join(case_contenu)
            
            # 3. Assemblage de la ligne (Contenu 3 caractères + '|')
            # Remplacement de l'ancienne logique (ligne + " " + case + " " + "|")
            ligne = ligne + contenu_final_3_char + "|" 
            
            j = j + 1
            
        print(ligne)
        print(sep)
        i = i + 1

#---------Question 5 : Programme Principal de la Partie 1

# Le code ci-dessous est pour tester uniquement la partie 1

def programme_principal_partie1():
    """
    Programme qui génère et affiche le plateau.
    """
    print("--- Initialisation du Plateau ---")
    
    # 1. Initialisation des bonus (Q1)
    bonus = init_bonus()
    
    # 2. Initialisation des jetons (Q2)
    jetons = init_jetons()
    
    # [Optionnel : Placer un jeton pour tester l'affichage Q4]
    # jetons[7][7] = 'A' # Case centrale (MD, 'D')
    # jetons[0][0] = 'B' # Case coin (MT, '*')

    # 3. Affichage du plateau complet (Q4)
    print("\nAffichage du Plateau (Jetons et Bonus) :")
    affiche_bonus_et_jetons(bonus, jetons)



#### PARTIE 2 : LA PIOCHE (Q7-Q11)#############################################

#---------Question 7

import random

def init_pioche_alea():
    """
    Génère une liste de 100 caractères majuscules aléatoires et 2jokers
    Renvoie la liste des jetons mélangés.
    """
    #liste_caracteres = [[caractere, score, nombre d'occurrences],....,[]]
    liste_caracteres = [["A",1,9],["B",3,2],["C",3,2],["D",2,3],["E",1,15],
                     ["F",4,2],["G",2,2],["H",4,2],["I",1,8],["J",8,1],
                     ["K",10,1],["L",1,5],["M",2,3],["N",1,6],["O",1,6],
                     ["P",3,2],["Q",8,1],["R",1,6],["S",1,6],["T",1,6],["U",1,6],
                     ["V",4,2],["W",10,1],["X",10,1],["Y",10,1],["Z",10,1],["?",0,2]]
    pioche = []
    
    # Construction de la liste complète
    for i in range(len(liste_caracteres)):
        for j in range(liste_caracteres[i][2]):
            pioche.append(liste_caracteres[i][0])  #ajouter la lettre

    # Mélange final
    random.shuffle(pioche)
    return pioche

#---------Question 8
def piocher(x,sac):
    """
    x (int): Le nombre de jetons à piocher
    sac (list): La liste des jetons dans la pioche
    Pioche x jetons dans le sac.
    Modifie le sac en supprimant les jetons piochés
    Renvoie la liste des jetons piochés
    Si le sac contient moins de x jetons, renvoie tous les jetons restants.
    """
    if x<=len(sac):
        nb_a_piocher = x
    else:
        nb_a_piocher = len(sac) # pour que le nombre de tirage ne dépasse pas le nombre de jetons restants dans le sac
    tirage = random.sample(sac, nb_a_piocher) #creer une liste qui tire aleatoirement (nb_a_piocher) jetons du sac
    for jet in tirage:  
        sac.remove(jet) #retirer un jeton du sac
    return tirage

#---------Question 9
def completer_main(main, sac):
    """
    Complète la main d'un joueur jusqu'à 7 jetons en piochant dans le sac.
    Modifie directement la main et le sac.
    Ne renvoie rien
    """
    while len(main) < 7 and len(sac) > 0: #len(sac)>0: pour s'assurer qu'il reste des jetons dans le sac
        # On pioche un jeton aléatoire
        tirage = piocher(1, sac)
        main.extend(tirage)

#---------Question 10
def echanger(jetons, main, sac):
    """
    Échange des jetons de la main avec des jetons du sac.
    jetons : liste des jetons à échanger
    main : liste de jetons dans la main du joueur
    sac : liste de jetons dans le sac
    Retourne True si l'échange a réussi, False sinon.
    """
    # Vérifier que tous les jetons à échanger sont dans la main
    temp_main = main.copy()# creer une copie de liste de jetons dans la main
    for jet in jetons:
        if jet in temp_main:
            temp_main.remove(jet)
        else:
            return False  # Impossible d'échanger car un jeton n'est pas dans la main

    # Vérifier qu'il y a assez de jetons dans le sac pour faire l'échange
    if len(sac) < len(jetons):
        return False

    # Retirer les jetons de la main et les remettre dans le sac
    for jet in jetons:
        main.remove(jet)
        sac.append(jet)
    
    # Mélanger le sac
    random.shuffle(sac)

    # Piocher autant de jetons dans le sac pour compléter la main
    nouveaux_jetons = piocher(len(jetons), sac) #retire du sac un jeton à l'indice jet
    main.extend(nouveaux_jetons)    #l'ajoute à la main

    return True #si l'échange a réussi


# PARTIE 3 : CONSTRUCTIONS DE MOTS (12-18)#############################################
#---------Question 12
def generer_dictfr(nf='littre.txt'):
    """Liste des mots Français en majuscules sans accent.
    >>> len(generer_dictfr())
    73085
    """
    mots = []
    with Path(nf).open(encoding='utf_8') as fich_mots:
        for line in fich_mots:
            mots.append(line.strip().upper())
    return mots

#---------Question 13
def select_mot_initiale(motsfr, let):
    """
    Renvoie tous les mots du dictionnaire commençant par la lettre let.
    motsfr : liste de mots (déjà en majuscules)
    let : caractère majuscule
    """
    rep = []
    for mot in motsfr:
        if len(mot) > 0 and mot[0] == let:
            rep.append(mot)
    return rep

#---------Question 14
def select_mot_longueur(motsfr, lgr):
    """
    Renvoie une liste de tous les mots de motsfr
    ayant une longueur égale à lgr.
    """
    rep = []
    for mot in motsfr:
        if len(mot) == lgr:
            rep.append(mot)
    return rep

#---------Question 15 + Question 17
def mot_jouable(mot, ll):
    """
    Vérifie si le mot peut être formé avec les lettres de la liste ll.
    ll: liste des lettres disponibles
    mot: mot à tester
    Le joker '?' peut remplacer n'importe quelle lettre.
    Renvoie True si le mot peut être formé, False sinon.
    """
    ll_copy = list(ll) # copie pour ne pas modifier la main
    for lettre in mot:
        jouable = False
        i = 0
        # Chercher les lettres correspondantes dans la liste ll_copy
        while i<len(ll_copy) and jouable == False:
            if ll_copy[i] == lettre or ll_copy[i] == '?': # '?' est joker
                ll_copy.pop(i)# retirer la lettre utilisée
                jouable = True
            else:
                i = i+1
        if not jouable:
            return False
    return True

#---------Question 16 
def mots_jouables(motsfr, ll):
    """Renvoie la liste des mots jouables avec les lettres de ll."""
    resultat = []
    for mot in motsfr:
        if mot_jouable(mot, ll):
            resultat.append(mot)
    return resultat

#---------Question 18

def mot_jouable_complet(mot, main, jetons_plateau):
    """
    Vérifie si le mot peut être formé en utilisant les jetons de 
    la main du joueur et les jetons déjà présents sur le plateau.
    
    Arguments:
        mot (str): Le mot à vérifier.
        main (list): Les jetons dans la main du joueur.
        jetons_plateau (list): Les jetons du plateau utilisés pour former le mot.
        
    Renvoie True si le mot est jouable, False sinon.
    """
    
    # 1. Identifier les lettres qui doivent être fournies par la main.
    plateau_copy = list(jetons_plateau)
    lettres_manquantes = []
    
    for lettre_requise in mot:
        trouve_sur_plateau = False
        
        # Chercher la lettre requise dans les jetons du plateau
        index = 0
        while index < len(plateau_copy) and not trouve_sur_plateau:
            if plateau_copy[index] == lettre_requise or plateau_copy[index] == '?':
                plateau_copy.pop(index) # On utilise ce jeton du plateau (retrait)
                trouve_sur_plateau = True
            else:
                index = index + 1
        
        # Si la lettre n'a pas été trouvée sur le plateau, elle doit venir de la main
        if not trouve_sur_plateau:
            lettres_manquantes.append(lettre_requise)
            
    # 2. Vérifier si la main du joueur peut fournir toutes les lettres manquantes (Logique Q17/Joker)
    
    main_copy = list(main)
    
    for lettre_manquante in lettres_manquantes:
        jouable = False
        i = 0
        
        # Chercher la lettre manquante (ou un joker) dans la main
        while i < len(main_copy) and jouable == False:
            if main_copy[i] == lettre_manquante or main_copy[i] == '?': 
                main_copy.pop(i)
                jouable = True
            else:
                i = i + 1
                
        if not jouable:
            return False # La main ne peut pas fournir le jeton requis
            
    return True # Toutes les lettres ont été comptabilisées


def mots_jouables_complet(motsfr, main_joueur, jetons_plateau):
    """
    Filtre le dictionnaire (motsfr) pour trouver tous les mots jouables 
    en utilisant les jetons de la main et ceux du plateau.
    """
    mots_valides = []
    
    for mot in motsfr:
        if mot_jouable_complet(mot, main_joueur, jetons_plateau):
            mots_valides.append(mot)
            
    return mots_valides


# PARTIE 4 : VALEUR D'UN MOT (19-24)###################################################
#---------Question 19
def generer_dico() :
    """Dictionnaire des jetons.

    >>> jetons = generer_dico()
    >>> jetons['A'] == {'occ': 9, 'val': 1}
    True
    >>> jetons['B'] == jetons['C']
    True
    >>> jetons['?']['val'] == 0
    True
    >>> jetons['!']
    Traceback (most recent call last):
    KeyError: '!'
    """
    jetons_dict = {}
    jetons_ll = []
    with Path('lettres.txt').open(encoding='utf_8') as lettres :
        for ligne in lettres :
            l, v, o = ligne.strip().split(';')
            lettre = l
            valeur = int(v)
            occurrence = int(o)
            
            # Format Dictionnaire Python (Q19)
            jetons_dict[lettre] = {'occ': occurrence, 'val': valeur}
            
            # Format Liste de Listes (LL) pour Q21/Q22
            jetons_ll.append([lettre, valeur, occurrence]) 
            
    # Retourne les deux structures (dict, list)
    return jetons_dict, jetons_ll

#---------Question 20
import random
def init_pioche(dico_valeurs):
    """
    Initialise la pioche (le sac de jetons) en utilisant les fréquences 
    fournies par le dictionnaire des jetons (dico_valeurs).
    
    Arguments:
        dico_valeurs (dict): Dictionnaire au format {Lettre: {'occ': N, 'val': M}} (Q19).
        
    Renvoie: La liste mélangée de tous les jetons
    """
    pioche = []
    
    # Parcourt les clés (les lettres) dans le dictionnaire
    for lettre in dico_valeurs:

        # Accède au sous-dictionnaire d'informations en utilisant l'opérateur []
        info = dico_valeurs[lettre]
        
        # Accède à la fréquence ('occ') dans le sous-dictionnaire
        frequence = info['occ']
        
        # Ajoute la lettre le nombre exact de fois selon sa fréquence
        for _ in range(frequence):
            pioche.append(lettre)
    
    # Mélange aléatoirement
    random.shuffle(pioche)
    
    return pioche


#---------Question 21
    
import random
    
def init_pioche_dico(dico):                  # Crée une pioche à partir du dictionnaire des lettres
    """
    Initialise la pioche (sac) en utilisant les fréquences fournies 
    par le dictionnaire de jetons (dico).

    Renvoie la liste mélangée.
    
    Arguments:
        dico (list): La liste de listes [Lettre, Valeur, Fréquence] de Q20.
    """
    pioche = []
    for jeton_info in dico:                   # Parcourt les jetons du dictionnaire ~ [Lettre, Valeur, Occurrence]
        lettre = jeton_info[0]                # Lettre de chaque jeton -> Utilisation de l'index 0 (VALIDE pour LL)
        occ = jeton_info[2]                   # Nombre d'occurrences de la lettre -> Utilisation de l'index 2 (VALIDE pour LL)
        for _ in range(occ):                  # Ajoute la lettre à la pioche selon le nombre d'occurrences
            pioche.append(lettre)
    random.shuffle(pioche)                    # Mélange la pioche pour plus d'aléatoire
    return pioche                             # Retourne la pioche mélangée

#---------Question 22
def valeur_mot(mot, dico):
    """
    Calcule la valeur d'un mot avec le dictionnaire (Liste de Listes).
    Ajoute un bonus de 50 points si le mot utilise 7 lettres (Scrabble).
    """
    valeur_totale = 0
    
    # Calcul de la valeur des lettres
    for lettre in mot:
        if lettre == '?':
            valeur_totale += 0  # Joker vaut 0
        else:
            # Parcourir le dictionnaire pour trouver la valeur de la lettre
            i = 0
            while i < len(dico) and dico[i][0] != lettre:
                i += 1
            if i < len(dico):
                valeur_totale += dico[i][1]

    #Bonus de scrable: 50 points si le joueur place 7 lettres
    if len(mot) == 7:
        valeur_totale += 50
    return valeur_totale

#---------Question 23
def meilleur_mot(motsfr, ll, dico):
    """
    Retourne le mot jouable de plus haute valeur.
    motsfr: liste des mots autorisés.
    ll: liste des lettres disponibles dans la main du joueur.
    dico: dictionnaire des valeurs de lettres [Lettre, Valeur, Fréquence].
    """
    meilleur = ""
    meilleure_valeur = -1  # Initialiser à -1 est plus sûr pour les valeurs de 0
    
    for mot in motsfr:
        # Vérifier si le mot est jouable avec la main 
        if mot_jouable(mot, ll):
            
            # Calculer sa valeur (fonction de la Q22)
            v = valeur_mot(mot, dico)
            
            # Vérifier si c'est le meilleur mot trouvé jusqu'à présent?
            if v > meilleure_valeur:
                meilleure_valeur = v
                meilleur = mot
                
    # Retourne le meilleur mot trouvé, ou la chaîne vide si aucun mot n'a été trouvé.
    return meilleur

#---------Question 24
def meilleurs_mots(motsfr, main, dico):
    """Retourne la liste de tous les mots jouables de valeur maximale."""
    max_val = -1
    liste_meilleurs_mots = []
    for mot in motsfr:
        if mot_jouable(mot, main):
            v = valeur_mot(mot, dico)
            if v > max_val:
                max_val = v
                liste_meilleurs_mots = [mot]
            elif v == max_val:
                liste_meilleurs_mots.append(mot)
    # Retourne une liste de tous les mot ayant la même valeur maximale
    # ou une liste vide si aucun mot n'a été jouable.
    return liste_meilleurs_mots




# PARTIE 5 : PREMIER PROGRAMME PRINCIPAL (25-28)###################################################
sac = init_pioche_alea()
motsfr = generer_dictfr("littre.txt")

#---------Question 25 

import random

# Cette fonction suppose que les fonctions suivantes existent:
# completer_main (Q9), 
# mot_jouable (Q15,Q17),
# generer_dict(Q20)
# valeur_mot (Q22)

def tour_joueur(joueur, sac, motsfr, dico):
    """
    Gère le tour d'un joueur.
    joueur (list): [nom, main, score]
    sac (list): La pioche de jetons
    motsfr (list): Le dictionnaire des mots français autorisés
    dico (list): Le dictionnaire des valeurs des jetons (Q20)
    """
    nom = joueur[0]
    main = joueur[1]
    score = joueur[2]
    
    print(f"\n--- TOUR DE {nom.upper()} (Score: {score}) ---")
    print(f"Main actuelle: {main}")
    
    # affiche_jetons(main) 

    action = input("Que voulez-vous faire ? (passer/echanger/proposer) : ").strip().lower()
    
    # ----------------- 1er choix: passer ------------------
    if action == "passer":
        print(f"{nom} passe son tour.")
        return # Fin du tour
        
    # ----------------- 2e choix: echanger -----------------
    elif action == "echanger":

        # Demander combien de lettres le joueur veut échanger
        nb = int(input(f"Combien de lettres voulez-vous échanger ? (max {len(joueur[1])}) : "))
        if nb > 7 or nb <= 0:
            print("Nombre invalide, échange annulé.")
            return 
        elif nb > len(sac):
            print("Pas assez de lettres dans le sac pour échanger.")
            return 
        else:
            jetons_a_echanger = []
            for i in range(nb):
                # On prend les premières lettres de la main pour l'échange
                jet = main.pop(0)
                jetons_a_echanger.append(jet)
        
            # Remettre les lettres dans le sac et piocher de nouvelles lettres
            sac.extend(jetons_a_echanger)
            random.shuffle(sac)
        
            # Piocher autant de lettres échangées
            for k in range(nb):
                main.append(sac.pop())
        
            print(f"Échange de {nb} jetons effectué. Nouvelle main : {main}")
       
        return # Fin du tour

    # ----------------- 3e choix: proposer ------------------
    elif action == "proposer":
        mot = input("Mot à proposer : ").strip().upper()
        
        # Vérifier si le mot est dans le dictionnaire des mots français (motfr) et jouable.
        if mot in motsfr and mot_jouable(mot, main):
            
            # Calculer le score
            pts = valeur_mot(mot, dico)
            
            # Mise à jour du score
            joueur[2] += pts
            
            # Retirer les lettres jouées de la main
            main_temp = main[:] 
            for lettre in mot:
                if lettre in main_temp:
                    main_temp.remove(lettre)
                elif '?' in main_temp:
                    main_temp.remove('?')
            
            # Mettre à jour la main et la compléter
            joueur[1] = main_temp
            completer_main(joueur[1], sac) 
            
            print(f"Mot accepté ! Valeur : {pts} points. Nouveau score : {joueur[2]}")
            print(f"Nouvelle main après pioche: {joueur[1]}")
            
        else:
            print("Mot incorrect ou impossible avec la main.")
        
        return # Fin du tour 
        
    # ----------------- Choix invalide ------------------
    else:
        print("Action invalide, tour perdu.")
        return

#---------Question 26  
def partie_finie(sac, main):
    """
    Détecte la fin de partie:
    Renvoie True si le joueur ne peut pas piocher assez de lettres pour compléter sa main à 7.
    sac (list): La pioche de jetons.
    main (list): La main actuelle du joueur.
    """
    # Calculer le nombre de jetons manquants pour arriver à 7
    jetons_manquants = 7 - len(main)
    
    # Si la taille du sac est inférieure au nombre de jetons dont le joueur a besoin, le jeu termine.
    if len(sac) < jetons_manquants:
        return True
    else:
        # Si le sac peut encore fournir les jetons nécessaires, le jeu continue.
        return False

#---------Question 27
def prochain_joueur(indice_actuel, nb_joueurs):
    """
    Détecte le joueur suivant dans l'ordre
    indice_actuel (int): l'indice du joueur dont le tour vient de se terminer.
    nb_joueurs (int): le nombre total de joueurs
    """
    # Vérifie si le joueur actuel est le dernier joueur dans la liste
    # Le dernier indice est nb_joueurs - 1)
    if indice_actuel == nb_joueurs - 1:
        # Si c'est le dernier joueur, on revient au premier (indice 0)
        return 0
    else:
        # Sinon, on passe au joueur suivant
        return indice_actuel + 1

    



#======================================================

# PARTIE 6 : PLACEMENT DE MOT (Q29-Q33) ###################################################

#---------Question 29

def lire_coords(plateau):
    """
    Demande des coordonnées et les filtre. 
    plateau (list de listes): La grille 15x15 des jetons déjà placés.
    Renvoie: Les indices [i, j] de la case vide choisie (0 à 14).
    """
    valide = False
    while valide == False:
        # Saisie des coordonnées
        ligne = input("Entrez numéro de ligne (1-15) : ")
        while ligne not in [str(n) for n in range(1,16)]:
            ligne = input("Entrez numéro de ligne (1-15) : ")
        ligne = int(ligne)
            
        colonne = input("Entrez numéro de colonne (1-15) : ")
        while colonne not in [str(n) for n in range(1,16)]:
            colonne = input("Entrez numéro de colonne (1-15) : ")
        colonne = int(colonne)
    
        # Conversion en indices Python (de 0 à 14)
        i = ligne - 1
        j = colonne - 1
    
        # Vérification de la case vide
        if plateau[i][j] != "":
            print(f"Erreur : Case ({ligne},{colonne}) déjà occupée par '{plateau[i][j]}'.")
            valide = False
        else:
            valide = True     
    
    # Si toutes les vérifications passent, on retourne le résultat 
    return [i, j]

#---------Question 30
def tester_placement(jetons, i, j, direction, mot):
    """
    Renvoie les lettres nécessaires de la main pour placer le mot,
    ou [] si impossible
    i(0-14): indice de ligne du plateau
    j(0-14): indice de colonne du plateau
    """
    needed = []
    if direction == "H": #horizontal
        if j + len(mot) > 15:
            return []  # dépasse le plateau
        for k in range(len(mot)):
            case = jetons[i][j+k]
            if case == "":
                needed.append(mot[k])
            elif case != mot[k]:
                return []  # conflit avec lettre déjà posée
    elif direction == "V": #vertical
        if i + len(mot) > 15:
            return []
        for k in range(len(mot)):
            case = jetons[i+k][j]
            if case == "":
                needed.append(mot[k])
            elif case != mot[k]:
                return []
    else: #direction n'est pas horizontal ou vertical
        return []
    return needed

#---------Question 31

def placer_mot(plateau, main, mot, i, j, direction):
    """ Place le mot sur le plateau si possible, utilise les lettres de la main.
        Retourne True si succès, False sinon"""
        
    # 1. Tester la validité du placement (bornes, conflits, au moins 1 jeton posé)
    needed = tester_placement(plateau, i, j, direction, mot)
    
    # Si tester_placement retourne [], le coup est invalide (conflit, débordement, ou mot déjà là).
    if needed == []:
        return False
        
    # 2. Vérifier si la main du joueur contient tous les jetons nécessaires (needed)
    main_copy = list(main) 
    
    for lettre_requise in needed:
        trouve = False
        # Chercher la lettre requise dans la main
        if lettre_requise in main_copy:
            main_copy.remove(lettre_requise)
            trouve = True
        elif '?' in main_copy:# Utilisation du Joker
            main_copy.remove('?')
            trouve = True
            
        if not trouve: # Si la main ne peut pas fournir toutes les lettres
            return False 
    
    # --- Si nous arrivons ici, le placement est possible et la main est suffisante pour le placement des jetons ---
    
    # 3. Placement sur le plateau et Modification de la main originale
    
    if direction == "H":
        for k in range(len(mot)):
            # Placer uniquement dans les cases vides
            if plateau[i][j + k] == "":
                lettre_a_placer = mot[k]
                
                # Trouver l'indice de la lettre dans la main originale (main) et la placer sur le plateau.
                if lettre_a_placer in main:
                    main.remove(lettre_a_placer)
                    plateau[i][j + k] = lettre_a_placer
                elif "?" in main:
                    main.remove("?")
                    plateau[i][j + k] = lettre_a_placer #Place la lettre spécifique, pas "?"
                    valeur_lettre = 0 # Joker sur plateau = 0 points
                    
    elif direction == "V":
        for k in range(len(mot)):
            if plateau[i + k][j] == "":
                lettre_a_placer = mot[k]
                
                if lettre_a_placer in main:
                    main.remove(lettre_a_placer)
                    plateau[i + k][j] = lettre_a_placer
                elif "?" in main:
                    main.remove("?")
                    plateau[i + k][j] = lettre_a_placer
                    
    return True

#---------Question 32
def valeur_mot_avec_bonus(mot, dico_valeur, PLATEAU_BONUS, i, j, direction):
    """
    Calcule le score d'un mot avec les bonus du plateau.

    Arguments:
        mot (str): le mot joué
        dico_valeur (dict): dictionnaire de valeurs, soit simple {lettre: val}, 
                            soit complexe {lettre: {'val': val, 'occ': n}}
        PLATEAU_BONUS (list): plateau 15x15 avec les bonus ('LD', 'LT', 'MD', 'MT', '')
        i, j (int): position de départ (indices Python 0-14)
        direction (str): 'H' ou 'V'

    Retourne:
        int: score total
    """
    score_mot = 0
    multiplicateur_mot_total = 1
    longueur = len(mot)

    # Déplacement selon la direction
    if direction == 'H':
        di, dj = 0, 1
    elif direction == 'V':
        di, dj = 1, 0
    else:
        return 0  # Direction invalide

    k = 0
    while k < longueur:
        lettre = mot[k]

        # Récupération de la valeur de la lettre
        info_val = dico_valeur[lettre]
        if 'val' in info_val:
            valeur_lettre = info_val['val']
        else:
            valeur_lettre = info_val

        # Coordonnées actuelles
        current_i = i + k * di
        current_j = j + k * dj

        # Bonus de la case
        bonus = PLATEAU_BONUS[current_i][current_j]
        multiplicateur_lettre = 1

        if bonus == 'LD':
            multiplicateur_lettre = 2
        elif bonus == 'LT':
            multiplicateur_lettre = 3
        elif bonus == 'MD':
            multiplicateur_mot_total *= 2
        elif bonus == 'MT':
            multiplicateur_mot_total *= 3

        # Ajout du score
        score_mot += valeur_lettre * multiplicateur_lettre

        k += 1

    score_mot *= multiplicateur_mot_total

    # Bonus 50 points pour mot de 7 lettres
    if longueur == 7:
        score_mot += 50

    return score_mot

#---------Question 33

def calculer_score_coup(plateau, VALEURS_JETONS, PLATEAU_BONUS, mot_principal, i, j, direction):
    """
    Calcule le score total d'un coup, incluant le mot principal et tous les mots croisés.
    Utilise une liste pour gérer les mots croisés uniques
    Explication des Arguments:
    1. plateau (list de listes): La grille de jeu (jetons déjà posés).
    2. VALEURS_JETONS (dictionnaire): Dictionnaire des points pour chaque lettre (Q19/Q20).
    3. PLATEAU_BONUS (list de listes): Matrice des cases bonus (LD, LT, MD, MT).
    4. mot_principal (str): Le mot placé par le joueur.
    5. i (int)(0-14): Coordonnée de ligne de la première lettre du mot.
    6. j (int)(0-14): Coordonnée de colonne de la première lettre du mot.
    7. direction (str): Direction du placement ("H" ou "V").
    """
    
    score_total = 0
    mots_croises_comptes = []
    
    # 1. Calculer le score du mot principal (Q32)
    score_principal = valeur_mot_avec_bonus(mot_principal, VALEURS_JETONS, PLATEAU_BONUS, i, j, direction)
    score_total += score_principal
    
    # 2. Déterminer les directions
    if direction == "H":
        direction_croisee = "V"
        di_main, dj_main = 0, 1
        di_cross, dj_cross = 1, 0
    else: # V
        direction_croisee = "H"
        di_main, dj_main = 1, 0
        di_cross, dj_cross = 0, 1

    # 3. Identifier et calculer les mots croisés
    
    # Parcourir chaque jeton posé dans le mot principal
    for k in range(len(mot_principal)):

        # Coordonnées du jeton posé
        pos_i = i + di_main * k
        pos_j = j + dj_main * k
        
        # Le jeton posé est le point d'ancrage du mot croisé potentiel
        
        # Vérifier si ce jeton crée un mot croisé (longueur > 1, ou longueur > 2 si premier coup)
        
        # (A) Trouver le début du mot croisé (remonter jusqu'à la première case non vide)
        start_i, start_j = pos_i, pos_j
        while 0 <= start_i - di_cross < 15 and 0 <= start_j - dj_cross < 15 and plateau[start_i - di_cross][start_j - dj_cross] != "":
            start_i -= di_cross
            start_j -= dj_cross
            
        # (B) Reconstruire le mot croisé (avancer jusqu'à la dernière case non vide)
        mot_croise = ""
        current_i, current_j = start_i, start_j
        while 0 <= current_i < 15 and 0 <= current_j < 15 and plateau[current_i][current_j] != "":
            mot_croise += plateau[current_i][current_j]
            current_i += di_cross
            current_j += dj_cross
            
        # (C) Évaluer le mot croisé
        if len(mot_croise) > 1:
            # S'il y a un mot croisé, calculer son score
            score_croise = valeur_mot_avec_bonus(mot_croise, VALEURS_JETONS, PLATEAU_BONUS, start_i, start_j, direction_croisee)
            score_total += score_croise
            
    # 3. BONUS SCRABBLE 
    if len(mot_principal) == 7:
         score_total += 50
        
    return score_total

# ==============================================================================

# PARTIE 7 : PROGRAMME PRINCIPAL COMPLET - BOUCLE DE JEU A X JOUEURS (Q34, Q35)###################################################

#---------Question 34, 35 est question 25 modifée
import random

"""
Cette fonction suppose que les fonctions suivantes existent:
lire_coords (Q29), tester_placement (Q30), placer_mot (Q31),
valeur_mot_avec_bonus (Q32), completer_main (Q9, renommée ici piocher_jetons_manquants)
mot_jouable (Q15, Q17) -- Attention: n'est plus la seule vérification nécessaire!
affiche_plateau (supposée existante pour Q35D)
"""

def tour_joueur_modifie(plateau, sac, motsfr, VALEURS_JETONS, PLATEAU_BONUS, joueur):
    """
    Modifie tour_joueur pour appeler la fonction de placement de mot.
    
    Arguments:
        plateau (list): La grille de jeu (jetons posés).
        sac (list): La pioche de jetons.
        motsfr (list): Le dictionnaire des mots français autorisés.
        VALEURS_JETONS (dict): Le dictionnaire des valeurs des jetons (Q19/Q20).
        PLATEAU_BONUS (list): La matrice 15x15 des bonus.
        joueur (list): [nom, main, score]
    """
    nom = joueur[0]
    main = joueur[1]
    score = joueur[2]
    
    print(f"\n--- TOUR DE {nom.upper()} (Score: {score}) ---")
    print(f"Main actuelle: {main}")
    
    action = input("Que voulez-vous faire ? (passer/echanger/proposer) : ").strip().lower()
    
    # ----------------- Choix: passer/echanger (non modifiés) ------------------
    # (le code pour "passer" et "echanger" de Q25 reste ici
    if action == "passer":
        print(f"{nom} passe son tour.")
        return

    elif action == "echanger":
        nb = int(input(f"Combien de lettres voulez-vous échanger ? (max {len(main)}) : "))
        if 0 < nb <= len(main) and nb <= len(sac):
            jetons_a_echanger = [main.pop(0) for _ in range(nb)]
            sac.extend(jetons_a_echanger)
            random.shuffle(sac)
            [main.append(sac.pop()) for _ in range(nb)]
            print(f"Échange de {nb} jetons effectué. Nouvelle main : {main}")
        else:
            print("Échange invalide.")
        return

    # --------Q34: MODIFICATION pour "proposer" (Placement sur Grille) ------------------
    elif action == "proposer":
        
        # Boucle de validation jusqu'à ce qu'un mot vrai et plaçable soit trouvé
        placement_valide = False
        while not placement_valide:
            
            # 1. Saisie des paramètres de placement
            mot = input("Mot à proposer : ").strip().upper()
            
            # Q35A: Vérification initiale si le mot est dans le dictionnaire français
            if mot not in motsfr:
                print("Mot non valide dans le dictionnaire français.")
                return # Sort du tour du joueur
            else:
                print("Mot accepté.")
                print("Coodonnées de la première lettre du mot:")
                # Si le mot est valide, on continue le processus
                # Obtient des coordonnées valides
                coords = lire_coords(plateau) 
                # Si lire_coords permet une annulation (ex: retourne None ou False)
                if not coords:
                    print("Placement annulé.")
                    return # Sort du tour du joueur
                i, j = coords 
                direction = input("Entrez direction (H/V) : ").upper()
            
                # 2. Tester si le placement est possible et obtenir les lettres nécessaires
                # L'implémentation de Q30 doit aussi vérifier si la main peut fournir les lettres
                needed = tester_placement(plateau, i, j, direction, mot)
            
                # Si needed n'est pas [] et si la main peut fournir les lettres 
                if needed: 
                    # On pourrait ajouter une vérification que le mot est "ancre" (touche au moins 1 jeton existant, sauf premier coup)
                
                    # Q35B: PLACER LE MOT 
                    # placer_mot doit renvoyer True/False et modifier plateau et main/score
                    succes = placer_mot(plateau, main, mot, i, j, direction)
                
                    if succes:
                        placement_valide = True
                    
                        # Q35E: Calculer la valeur du mot et mettre à jour le score
                        score_obtenu = valeur_mot_avec_bonus(mot, VALEURS_JETONS, PLATEAU_BONUS, i, j, direction) # Q32
                        joueur[2] += score_obtenu # Mise à jour du score
                        print(f"Mot placé avec succès ! Score pour ce coup : {score_obtenu}")
                    
                        # Q35C: Repiocher les jetons manquants (main doit revenir à 7)
                        # Supposons que completer_main est maintenant une fonction qui gère cette pioche
                        completer_main(main, sac) 
                    
                        # Q35D: Afficher le plateau
                        # affiche_plateau(plateau) # Affichage du plateau modifié
                        print(f"Nouvelle main après pioche: {main}")

                    else:
                        # Si placer_mot retourne False (lettres insuffisantes dans la main)
                        print("Erreur: Placement impossible (lettres manquantes ou règle non respectée)")
                            
        return # Fin du tour après placement réussi

    # ----------------- Choix invalide ------------------
    else:
        print("Action invalide, tour perdu.")
        return
    
 
# #=========Question 28 + 34 + 35: Programme principal ===============================================

def scrabble_principal():
    print("Bienvenue au Scrabble !")
    
    # 1. Charger le dictionnaire
    motsfr = generer_dictfr("littre.txt")
    print(f"Nombre de mots chargés : {len(motsfr)}")
    dico_dict, dico_ll = generer_dico() # Créer le dictionnaire de valeurs des jetons
    sac = init_pioche_dico(dico_ll) # Créer le sac (Pioche)
    
    # 2. Initialisation des joueurs 
    nb_joueurs = int(input("Nombre de joueurs : "))
    joueurs = []
    for i in range(nb_joueurs):
        nom = input(f"Nom du joueur {i+1} : ")
        main = []
        completer_main(main, sac)
        joueurs.append([nom, main, 0]) # [nom, main, score]

    # 3. Plateau et bonus
    bonus = init_bonus() # liste de listes des bonus
    plateau = init_jetons() # plateau vide au départ
    print("\nPLATEAU INITIAL :")
    affiche_bonus_et_jetons(bonus, plateau)
    
    # 4. Boucle de jeu (Basée sur l'arrêt détecté par partie_finie)
    print("DEBUT DE LA PARTIE")
    indice_joueur = 0
    jeu_en_cours = True

    while jeu_en_cours:
        joueur_courant = joueurs[indice_joueur]

        # Tour du joueur (avec placement sur plateau)
        tour_joueur_modifie(plateau, sac, motsfr, dico_dict, bonus, joueur_courant)

        # Afficher le plateau après le tour
        print("\nPLATEAU MIS À JOUR :")
        affiche_bonus_et_jetons(bonus, plateau)
    
        # Condition d'arrêt: Utiliser la fonction partie_finie
        # La fonction vérifie si le sac est vide et que le joueur courant a vidé sa main.
        if partie_finie(sac, joueur_courant[1]):
            print("\n FIN DE PARTIE : Condition de Q26 remplie (Sac vide et main du joueur vide).")
            jeu_en_cours = False

        # Détection du joueur suivant
        if jeu_en_cours:
            indice_joueur = prochain_joueur(indice_joueur, nb_joueurs)

    print("\n[FIN DE PARTIE] La partie est terminée.")

    # 5. Calcul des malus et scores finaux
    print("\n--- SCORES FINAUX ---")

    for joueur in joueurs:
        nom = joueur[0]
        main_restante = joueur[1]
        malus = valeur_mot("".join(main_restante), dico_ll)
        joueur[2] -= malus 
        print(f"{nom} : Score Final = {joueur[2]} (Malus {malus})")
    
    # 6. Déterminer le gagnant
    nb_joueurs_total = len(joueurs)
    
    if not joueurs:
        print("Aucun joueur n'a participé.")
        return

    # Initialisation de la liste des gagnants (évite le NameError)
    meilleur_score = joueurs[0][2] 
    gagnants = [joueurs[0][0]]

    # Parcourir la liste des joueurs à partir du deuxième joueur
    for i in range(1, nb_joueurs_total):
        joueur = joueurs[i]
        score_actuel = joueur[2]
        nom_actuel = joueur[0]
    
        # CAS 1: Score plus élevé
        if score_actuel > meilleur_score:
            meilleur_score = score_actuel
            gagnants = [nom_actuel] # Réinitialiser la liste (nouveau meilleur score)
        
        # CAS 2: Score égal
        elif score_actuel == meilleur_score:
            gagnants.append(nom_actuel) # Ajouter à la liste des gagnants

    # Affichage final
    print("\nCLASSEMENT FINAL")
    if len(gagnants) > 1:
        noms_gagnants = ", ".join(gagnants)
        print(f"ÉGALITÉ! Les gagnants sont : {noms_gagnants.upper()}")
        print(f"Ils terminent tous avec {meilleur_score} points!")
    else: 
        print(f"LE GAGNANT EST {gagnants[0].upper()} avec {meilleur_score} points!")

# ------------------- LANCEMENT -------------------
if __name__ == "__main__":
    scrabble_principal()
