# Projet Cowsay — Compte-rendu

**Cours :** INF203 — Université Grenoble-Alpes
**Auteurs :** CHINIAN Shahrzad — DANG THI HAI Yen
**Année :** 2025–2026

---

## Table des matières

1. [Introduction](#1-introduction)
2. [Préliminaires : découverte de cowsay](#2-préliminaires--découverte-de-cowsay)
3. [Partie Bash](#3-partie-bash)
4. [Partie C](#4-partie-c)
5. [Partie Automates : Tamagoshi-vache](#5-partie-automates--tamagoshi-vache)

---

## 1. Introduction

On explore la commande `cowsay` en quatre étapes :

1. découverte de `cowsay` et de ses options (**Section 2**) ;
2. écriture de scripts **Bash** qui font réciter à la vache différentes suites numériques (**Section 3**) ;
3. réimplémentation de `cowsay` en **C** avec ajout d'options et d'animations (**Section 4**) ;
4. conception d'un petit jeu **Tamagoshi-vache** basé sur un automate à trois états (**Section 5**).

L'ensemble des codes est livré dans le dépôt, accompagné de ce compte-rendu et d'un schéma de l'automate dans `automate/automate.txt`.

**Compilation des programmes C :**

```
$ cd C/        && clang -o newcow      newcowfinal.c
$ cd C/        && clang -o wildcow     wildcow.c
$ cd C/        && clang -o reading_cow reading_cow.c
$ cd automate/ && clang -o tamagoshi_cow tamagoshi_cow.c
```

**Exécution des scripts Bash :**

```
$ cd BASH/ && chmod +x cow_*
$ ./cow_kindergarten
$ ./cow_primaryschool 5
$ ./cow_smart "3+11"
```

Arborescence du projet :

```
ProjetCowsay/
├── compte_rendu.tex          (rapport principal)
├── compte_rendu.md           (version Markdown)
├── compte_rendu.pdf          (rapport compilé)
├── BASH/                     (scripts shell — Section 3)
│   ├── cow_kindergarten
│   ├── cow_primaryschool
│   ├── cow_highschool
│   ├── cow_college
│   ├── cow_university
│   ├── cow_smart
│   └── cow_crazy
├── C/                        (programmes C — Section 4)
│   ├── newcowfinal.c
│   ├── reading_cow.c
│   └── wildcow.c
└── automate/                 (Tamagoshi-vache — Section 5)
    ├── automate.txt
    └── tamagoshi_cow.c
```

---

## 2. Préliminaires : découverte de cowsay

`cowsay` est un programme qui affiche un texte dans une bulle de type bande dessinée, prononcée par une vache (ou un autre animal). Le manuel (`man cowsay`) liste les options qui permettent de modifier les yeux, la langue, l'animal, la mise en forme de la bulle ou l'humeur de la vache.

### 2.1 Tableau des options principales

| Option | Description | Exemple |
|--------|-------------|---------|
| `-e XX` | Modifie les yeux (2 caractères) | `cowsay -e "OO" "Coucou"` |
| `-T XX` | Modifie la langue (2 caractères) | `cowsay -T "U " "Bonjour"` |
| `-f file` | Choisit le visuel (vache, tux, dragon, …) | `cowsay -f tux "Hello"` |
| `-W n`  | Largeur maximale de la bulle de texte | `cowsay -W 20 "..."` |
| `-n`    | Pas de retour à la ligne automatique | `cowsay -n "..."` |
| `-b`    | Mode « borg » (yeux `==`) | `cowsay -b "..."` |
| `-d`    | Mode « dead » (yeux `xx`) | `cowsay -d "..."` |
| `-g`    | Mode « greedy » (yeux `$$`) | `cowsay -g "..."` |
| `-p`    | Mode « paranoid » (yeux `@@`) | `cowsay -p "..."` |
| `-s`    | Mode « stoned » (yeux `**`) | `cowsay -s "..."` |
| `-t`    | Mode « tired » (yeux `--`) | `cowsay -t "..."` |
| `-w`    | Mode « wired » (yeux `OO`) | `cowsay -w "..."` |
| `-y`    | Mode « youthful » (yeux `..`) | `cowsay -y "..."` |
| `-l`    | Liste les visuels disponibles | `cowsay -l` |

### 2.2 Exemples d'exécution

```
$ cowsay "Bonjour"
 _________
< Bonjour >
 ---------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||

$ cowsay -e "OO" -T "U " "Je suis surprise !"
 _____________________
< Je suis surprise ! >
 ---------------------
        \   ^__^
         \  (OO)\_______
            (__)\       )\/\
             U   ||----w |
                 ||     ||
```

Avec une autre vache (`-f tux`) :

```
$ cowsay -f tux "Linux !"
 _________
< Linux ! >
 ---------
   \
    \
        .--.
       |o_o |
       |:_/ |
      //   \ \
     (|     | )
    /'\_   _/`\
    \___)=(___/
```

---

## 3. Partie Bash

Pour chaque script, on donne un bref rappel de ce qu'il fait et une trace d'exécution.

### 3.1 `cow_kindergarten` — comptage de 1 à 10

Script qui fait réciter à la vache les chiffres de 1 à 10 avec une pause d'une seconde entre chaque.

**Trace d'exécution** (l'écran est rafraîchi entre chaque nombre, on ne montre ici que le premier et le dernier) :

```
$ ./cow_kindergarten
 ____________________________
< J'apprends a compter... 1 ! >
 ----------------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
   [ ... 1 seconde ... ]
 _____________________________
< J'apprends a compter... 10 ! >
 -----------------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Commentaires :** `seq 1 10` génère les nombres de 1 à 10, `sleep 1` fait une pause d'une seconde entre chaque, et `clear` efface l'écran pour donner l'effet d'animation.

### 3.2 `cow_primaryschool` — comptage jusqu'à `n`

**Trace d'exécution** (premier et dernier affichages) :

```
$ ./cow_primaryschool 5
 _____________
< Comptage : 1 >
 -------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
   [ ... ]
 _____________
< Comptage : 5 >
 -------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Commentaires :** vérification du nombre d'arguments avec `[ $# -ne 1 ]` et validation que `n >= 1` avant la boucle.

### 3.3 `cow_highschool` — suite des carrés

La vache prononce 1, 4, 9, …, n².

**Trace d'exécution :**

```
$ ./cow_highschool 4
 _________
< 1^2 = 1 >
 ---------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
   [ ... ]
 ___________
< 4^2 = 16 >
 -----------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

### 3.4 `cow_college` — suite de Fibonacci

**Trace d'exécution** (premier et dernier affichages, l'écran est rafraîchi entre chaque terme) :

```
$ ./cow_college 8
 _______________
< Fibonacci : 0 >
 ---------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
   [ ... 1, 1, 2, 3, 5, 8 ... ]
 ________________
< Fibonacci : 21 >
 ----------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Commentaires :** définition itérative `tmp ← a+b ; a ← b ; b ← tmp`. Cas particulier `n ≤ 1` traité séparément.

### 3.5 `cow_university` — nombres premiers

**Trace d'exécution :**

```
$ ./cow_university 15
 ___________________
< Nombre premier : 2 >
 -------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
   [ ... 3, 5, 7, 11 ... ]
 ____________________
< Nombre premier : 13 >
 --------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Commentaires :**
- Fonction `is_prime` : test des diviseurs impairs jusqu'à √n pour rester efficace même sur des `n` grands.
- Cas particuliers traités : `n < 2`, `n == 2`, `n` pair.

### 3.6 `cow_smart` — la vache calculatrice

Résout une opération arithmétique simple et affiche le résultat dans les yeux de la vache.

```
$ ./cow_smart "3+11"
 ___________
< 3+11 = 14 >
 -----------
        \   ^__^
         \  (14)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Commentaires :**
- `$((expr))` pour évaluer l'expression directement (Bash ne fait que des opérations entières).
- Extraction des deux premiers chiffres avec `cut -c1` et `cut -c2`. Si le résultat est à un seul chiffre, on remplace le 2ᵉ œil par `-`.

### 3.7 `cow_crazy` — la vache devine-nombre (Bonus)

Petit jeu : la vache pense à un nombre entre 1 et 100, le joueur doit le deviner en 10 essais maximum. Les yeux de la vache changent en fonction de la distance au bon nombre :

| Distance | Yeux | Indice |
|----------|------|--------|
| 0        | `OO` | BRAVO  |
| ≤ 3      | `**` | BRÛLANT |
| ≤ 10     | `@@` | Chaud  |
| ≤ 25     | `oo` | Tiède  |
| > 25     | `--` | Froid  |

**Trace d'une partie** (extrait) :

```
$ ./cow_crazy
 _________________________________________________
/ Je pense a un nombre entre 1 et 100... peux-tu  \
\ deviner ? (10 essais max)                       /
 -------------------------------------------------
        \   ^__^
         \  (..)\_______
            (__)\       )\/\
                ||----w |
                ||     ||

Essai 1/10 -> ton nombre : 50
 _____________________________
< C'est plus grand ! (Tiede...) >
 -----------------------------
        \   ^__^
         \  (oo)\_______
        ...
Essai 4/10 -> ton nombre : 73
 _____________________________________________
< BRAVO ! C'etait bien 73 ! Trouve en 4 essai(s) ! >
 ---------------------------------------------
        \   ^__^
         \  (OO)\_______
            (__)\       )\/\
             U  ||----w |
                ||     ||
```

**Commentaires :**
- Validation de l'entrée avec `grep -qE '^-?[0-9]+$'` pour rejeter les saisies non numériques.
- Modes `cowsay -f tux` / `-f stegosaurus` en fin de partie pour rendre le retour visuel plus expressif.

---

## 4. Partie C

### 4.1 `newcowfinal.c` — cowsay réimplémenté avec options

Réimplémentation de `cowsay` avec plusieurs options : yeux (`-e`), langue (`-T`), choix de l'animal (`-f`), affichage en miroir (`-m`), longueur de la queue (`-t`).

**Compilation :**

```
$ gcc -o newcow newcowfinal.c
```

**Traces d'exécution :**

```
$ ./newcow                            # vache par defaut
 \   ^__^
  \  (oo)\_______
     (__)\       )\/\
         ||----w |
         ||     ||

$ ./newcow -e "OO" -T "U "            # yeux + langue
 \   ^__^
  \  (OO)\_______
     (__)\       )\/\
      U  ||----w |
         ||     ||

$ ./newcow -t 4                       # queue allongee
 \   ^__^
  \  (oo)\_______
     (__)\       )\/\/\/\/\/\
         ||----w |
         ||     ||

$ ./newcow -m                         # mode miroir
            ^__^   /
    _______/(oo)  /
/\/(       /(__)
   | w----||
   ||     ||

$ ./newcow -f chat                    # autre animal
                     |\ /\
     __              |,\(_\
    ( (              |\,`   `-^
    \ \             :    `-'   )
     \ \            :          ;
      \ \             `-.   ,'
       \ \ ____________,'  (
        ; '                ;
        \                 /___,-.
         `,    ,_____|  ;'_____,'
       ,-' \  :      | :
      ( .-' \ `.__   | |
       \__)  `.__,'  |__)

$ ./newcow -f poisson                 # autre animal
         _,'_(
     ,-'     `-.
   ,'            \  ,-')
  /(o)  ,-.       `'  /
       )_.'       ,.  \
  `-._         _,-' `-.'
      `-( \---'
```

**Commentaires :**
- Fonction `affiche_ligne` qui gère le cas miroir : réflexion horizontale avec inversion des caractères directionnels (`(`/`)`, `/`/`\`, `<`/`>`).
- Trois animaux supportés : vache, chat, poisson. Pour les animaux à un seul œil, seuls `e1` et `t1` sont utilisés.
- Option `-t N` (Bonus) qui allonge la queue de la vache de `N` unités en construisant dynamiquement la chaîne `)\/\/\…`.

### 4.2 `wildcow.c` — la vache animée

Animation en 5 phases : la vache marche vers la droite (yeux qui clignotent), s'arrête et est surprise, rit (tremblement + langue), disparaît, puis réapparaît ailleurs avec un « Boooo ! ».

**Mécanismes ANSI utilisés :**

```c
void update()             { printf("\033[H\033[J"); }
void gotoxy(int x, int y) { printf("\033[%d;%dH", y, x); }
```

- `\033[H\033[J` : séquence ANSI qui ramène le curseur en (1,1) puis efface l'écran.
- `\033[y;xH` : positionne le curseur en colonne `x`, ligne `y`.
- `usleep(microsecondes)` (`#include <unistd.h>`) : pause sub-seconde nécessaire pour une animation fluide (ici 110 ms entre chaque pas).

**Déroulé des 5 phases de l'animation :**

1. La vache marche vers la droite ; ses yeux clignotent (`oo` ↔ `--`) toutes les 5 étapes.
2. Elle s'arrête (yeux `OO`) et est surprise : trois points d'exclamation clignotent au-dessus.
3. Elle rit : tremblement (alternance gauche/droite) avec les yeux `^^`, langue `U`, et le texte « Ha Ha Ha ! ».
4. L'écran s'efface (la vache disparaît).
5. Elle réapparaît ailleurs avec une bulle « Boooo ! ».

### 4.3 `reading_cow.c` — la vache qui apprend à lire

La vache lit un fichier caractère par caractère : chaque caractère apparaît dans sa gueule, puis est « avalé » et placé dans la bulle de texte au-dessus.

**Compilation et exécution :**

```
$ clang -o reading_cow reading_cow.c
$ echo "bonjour" > file
$ ./reading_cow file
```

**Trace au milieu de l'exécution** (le fichier contient `bonjour`) :

```
 _____
< bon >
 -----
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
             j   ||----w |
                 ||     ||
```

**Commentaires :**
- Lecture caractère par caractère avec `fgetc`.
- Si l'argument est `-` ou absent, la vache lit `stdin`.
- Les `\n` sont remplacés par des espaces pour ne pas casser la bulle.
- La largeur de la bulle s'adapte dynamiquement (`printf("< %-*s >", width, texte)`).

### 4.4 Difficultés rencontrées

- **La fonction `inverse` (mode miroir de `newcow`).** C'est de loin la partie qui nous a pris le plus de temps. Il ne suffit pas de retourner la chaîne caractère par caractère : il faut aussi inverser les caractères directionnels (`(` ↔ `)`, `/` ↔ `\`, `<` ↔ `>`, etc.) pour que le dessin reste cohérent. Plusieurs versions intermédiaires donnaient une vache « cassée » avant qu'on trouve la bonne manière de gérer toutes les paires.
- **Choix des animaux compatibles avec le miroir.** Une fois `inverse` écrite, il a fallu trouver des animaux dont la version retournée restait lisible et reconnaissable. Beaucoup de dessins ASCII deviennent incompréhensibles une fois mis en miroir : on a donc sélectionné `vache`, `chat` et `poisson` après plusieurs essais, en écartant les silhouettes trop asymétriques.

---

## 5. Partie Automates : Tamagoshi-vache

### 5.1 Modélisation : automate des trois états de santé

Avant de coder, on dessine l'automate des états de santé de la vache. Le diagramme détaillé est dans `automate/automate.txt`.

```
   +------------------+        fitness in {1..3, 7..9}
   |    LIFEROCKS     |  <-----+
   |  fitness 4..6    |        |
   +--------+---------+        |
            |                  |
            v                  |
   +------------------+        |
   |    LIFESUCKS     | -------+
   |  fitness 1..3    |
   |  ou      7..9    |
   +--------+---------+
            |
            | fitness in {0, 10}
            v
   +------------------+
   |   BYEBYELIFE     |   (etat absorbant : fin de partie)
   |  fitness in 0,10 |
   +------------------+
```

**Variables du système :**

| Variable    | Domaine     | Visible ? | Rôle |
|-------------|-------------|-----------|------|
| `fitness`   | [0, 10]     | Non       | Niveau de santé de la vache |
| `stock`     | [0, 10]     | Oui       | Réserve de nourriture du joueur |
| `lunchfood` | [0, stock]  | Oui       | Action du joueur à chaque tour |
| `digestion` | [-3, 0]     | Non       | Variable aléatoire (Nature) |
| `crop`      | [-3, +3]    | Non       | Variable aléatoire (Nature) |

**Équations de mise à jour :**

```
fitness ← clamp([0,10], fitness + lunchfood + digestion)
stock   ← clamp([0,10], stock   - lunchfood + crop)
```

### 5.2 Implémentation `tamagoshi_cow.c`

**Compilation et exécution :**

```
$ clang -o tamagoshi_cow tamagoshi_cow.c
$ ./tamagoshi_cow
```

**Architecture du code :**

| Fonction | Rôle |
|----------|------|
| `etat_sante(f)`        | Renvoie l'état (LIFEROCKS / LIFESUCKS / BYEBYELIFE) |
| `affiche_vache(etat)`  | Dessin ASCII différent selon l'état |
| `affiche_message(e)`   | Message décrivant l'état (sans révéler `fitness`) |
| `affiche_stock()`      | Jauge visuelle `[####......] 4/10` |
| `stock_update(l)`      | Met à jour `stock` avec `crop` aléatoire |
| `fitness_update(l)`    | Met à jour `fitness` avec `digestion` aléatoire |
| `demande_lunchfood()`  | Lit l'entrée, valide [0, stock], gère EOF |
| `affiche_score(d)`     | Écran final : cause du décès + durée de vie |

**Génération aléatoire :**

```c
time_t t;
srand((unsigned) time(&t));    /* graine basee sur l'heure */

int crop      = (rand() % 7) - 3;   /* [-3, +3] */
int digestion = -(rand() % 4);      /* [-3,  0] */
```

### 5.3 Choix de conception et bonus

**(a) Visuel des trois états.** Le joueur ne voit jamais `fitness` mais doit pouvoir distinguer les trois états. J'ai donc imaginé trois dessins de vache différents :

| État        | Yeux | Langue | Détail |
|-------------|------|--------|--------|
| LIFEROCKS   | `oo` | `U`    | Vache en pleine forme, langue tirée |
| LIFESUCKS   | `@@` | `~`    | Vache nauséeuse, langue qui pend |
| BYEBYELIFE  | `xx` | `_`    | Vache décédée, mention RIP |

Les états `lifesucks(1..3)` et `lifesucks(7..9)` sont visuellement identiques : c'est ce qui fait la difficulté du jeu.

**(b) Affichage de la cause du décès.** À la fin du jeu, on révèle si la vache est morte de faim (`fitness = 0`) ou de suralimentation (`fitness = 10`), comme retour pédagogique pour le joueur.

**(c) Bonus : `crop` borné quand le stock est quasi-vide.** Avec les règles brutes du PDF, quand le stock atteint 0 le joueur peut rester coincé :

- il ne peut donner que `lunchfood = 0`,
- `crop` peut tirer `-3, -2, -1, 0`, et le stock reste à 0,
- pendant ce temps `digestion` continue à faire baisser `fitness`,
- la vache meurt de faim sans que le joueur n'ait fait d'erreur.

On a donc ajouté la règle suivante :

```c
int reste = stock - lunchfood;
if (reste <= 1) {
    crop = rand() % 4;        /* [0, +3] : pas de mauvaise recolte */
} else {
    crop = (rand() % 7) - 3;  /* [-3, +3] : regle PDF normale */
}
```

**Justification :** quand il n'y a (presque) plus rien dans la réserve, il n'y a rien qui puisse « s'avariater » ; seul un nouvel apport est possible. Mathématiquement, cela garantit que le stock remonte strictement positif dès qu'il atteint 0, sans rendre le jeu trivial.

> *Résultats observés : sur 19 tours de test, séquence stock = (5, 0, 1, 0, 2, 1, 3, 0, 3, 3, 0, 1, 3, 1, 2, 0, 1, 3, 2). Le stock se redresse systématiquement après avoir touché 0.*

### 5.4 Traces d'exécution

**Scénario 1 : starvation (le joueur ne nourrit jamais).**

```
$ printf '\n0\n0\n0\n0\n0\n' | ./tamagoshi_cow
[ ... ]
[byebyelife] La vache est decedee.
Cause du deces : famine (starved).
Duree de vie : 4 tour(s).
```

**Scénario 2 : suralimentation (le joueur donne le maximum).**

```
$ ./tamagoshi_cow   (en donnant toujours stock unites)
[ ... ]
Cause du deces : suralimentation (overfed).
Duree de vie : 2 tour(s).
```

**Scénario 3 : stratégie équilibrée (1–2 unités par tour).**

```
[ ... ]
Duree de vie : 8 tour(s).
>> Beau score, vrai dresseur de vache !
```

Ces trois scénarios montrent que les deux causes de décès (famine et suralimentation) sont bien distinguées, et qu'une stratégie équilibrée permet de tenir plusieurs tours.
