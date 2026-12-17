/* tamagoshi_cow.c
 * ----------------
 * Petit jeu "Tamagoshi-vache" : il faut nourrir la vache pour
 * la faire survivre le plus longtemps possible.
 *
 * Usage       : ./tamagoshi_cow
 *
 * Etats possibles :
 *   - liferocks  (4..6)  : la vache est en pleine forme
 *   - lifesucks  (1..3 ou 7..9) : la vache ne se sent pas bien
 *   - byebyelife (0 ou 10) : la vache est decedee (jeu termine)
 *
 * Le joueur n'a JAMAIS acces a la valeur de fitness, il voit
 * uniquement l'etat de la vache (par son affichage) et le stock.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

/* Des etats*/
#define BYEBYELIFE 0
#define LIFESUCKS  1
#define LIFEROCKS  2

int fitness = 5;   /* niveau de sante (cache) */
int stock   = 5;   /* reserve de nourriture (visible)*/

/* Repositionne le curseur en haut a gauche */
void update() { printf("\033[H\033[J"); }

/* Renvoie l'etat de la vache en fonction de la variable fitness */
int etat_sante(int f) {
    if (f <= 0 || f >= 10) return BYEBYELIFE;
    if (f <= 3 || f >= 7)  return LIFESUCKS;
    return LIFEROCKS;
}

/* Affiche la vache en fonction de son etat de sante.*/
void affiche_vache(int etat) {
    switch (etat) {
        case LIFEROCKS:
            /* Vache en pleine forme*/
            printf("  \\   ^__^\n");
            printf("   \\  (oo)\\_______\n");
            printf("      (__)\\       )\\/\\\n");
            printf("       U   ||----w |\n");
            printf("           ||     ||\n");
            break;
        case LIFESUCKS:
            /* Vache nauseeuse*/
            printf("  \\   *__*\n");
            printf("   \\  (@@)\\_______\n");
            printf("      (__)\\       )\\/\\\n");
            printf("       ~   ||----w |\n");
            printf("           ||     ||\n");
            break;
        case BYEBYELIFE:
            /* Vache decedee*/
            printf("  \\   ____\n");
            printf("   \\  (xx)\\_______\n");
            printf("      (__)\\       )\\/\\\n");
            printf("       _   ||----w | RIP\n");
            printf("           ||     ||\n");
            break;
    }
}

/* Affiche message decrivant l'etat*/
void affiche_message(int etat) {
    switch (etat) {
        case LIFEROCKS:
            printf("\n[liferocks]  La vache est en pleine forme !\n"); break;
        case LIFESUCKS:
            printf("\n[lifesucks]  Hmm... la vache ne se sent pas bien.\n"); break;
        case BYEBYELIFE:
            printf("\n[byebyelife] La vache est decedee.\n"); break;
    }
}

/* Affichage le stock (entre 0 et 10)*/
void affiche_stock() {
    int i;
    printf("Stock : [");
    for (i = 0; i < 10; i++) {
        if (i < stock) printf("#");
        else printf(".");
    }
    printf("] %d/10\n", stock);
}

/* Met a jour le stock :  (stock - lunchfood) + crop
   Bonus : quand la reserve est quasi-vide (<= 1), il n'y a (presque)
   plus rien a faire avarier, donc crop est restreint a [0, +3]. */
int stock_update(int lunchfood) {
    int reste = stock - lunchfood;
    int crop;
    if (reste <= 1) {
        /* Reserve quasi-vide : pas de mauvaise recolte possible */
        crop = rand() % 4;          /* crop dans [0, +3] */
    } else {
        crop = (rand() % 7) - 3;    /* crop dans [-3, +3] */
    }
    stock = reste + crop;
    if (stock < 0)  stock = 0;
    if (stock > 10) stock = 10;
    return stock;
}

/* Met a jour fitness : (fitness + lunchfood) + digestion
   digestion est tire aleatoirement entre -3 (difficile) et 0 (optimale)*/
int fitness_update(int lunchfood) {
    int digestion = -(rand() % 4); /* digestion dans [-3, 0] */
    fitness = (fitness + lunchfood) + digestion;
    if (fitness < 0)  fitness = 0;
    if (fitness > 10) fitness = 10;
    return fitness;
}

/* Lit un entier "lunchfood" valide dans [0, stock]. Boucle tant que
   En cas de fin d'entree (EOF / Ctrl+D), on quitte proprement le jeu. */
int demande_lunchfood() {
    int lunchfood;
    int c;
    int r;
    while (1) {
        printf("\nQuantite de nourriture a donner (0 a %d) : ", stock);
        fflush(stdout);
        r = scanf("%d", &lunchfood);
        if (r == EOF) {
            /* Plus d'entree disponible : on termine la partie*/
            printf("\n[Fin de l'entree -- abandon de la partie]\n");
            exit(0);
        }
        if (r == 1 && lunchfood >= 0 && lunchfood <= stock) {
            /*Nettoyer le reste de la ligne avant de retourner */
            while ((c = getchar()) != '\n' && c != EOF) { }
            return lunchfood;
        }
        /* Entree invalide : on recommence */
        while ((c = getchar()) != '\n' && c != EOF) { }
        printf("  -> Entree invalide. Saisis un entier entre 0 et %d.\n", stock);
    }
}

/* Affichage final : score et message*/
void affiche_score(int duree_de_vie) {
    update();
    printf("===============================\n");
    printf("=========  GAME OVER  =========\n");
    printf("===============================\n\n");
    affiche_vache(BYEBYELIFE);
    affiche_message(BYEBYELIFE);

    if (fitness >= 10)
        printf("Cause du deces : suralimentation (overfed).\n");
    else
        printf("Cause du deces : famine (starved).\n");

    printf("\nDuree de vie : %d tour(s).\n", duree_de_vie);
    printf("Score final  : %d\n\n", duree_de_vie);

    if (duree_de_vie < 3)  printf(">> Debutant : essaie encore !\n");
    else if (duree_de_vie < 8)  printf(">> Pas mal, mais on peut faire mieux.\n");
    else if (duree_de_vie < 15) printf(">> Beau score, vrai dresseur de vache !\n");
    else printf(">> Championne du Tamagoshi-vache !\n");
}

int main() {
    int lunchfood;
    int duree_de_vie = 0;
    int etat;
    time_t t;

    /* Initialisation du generateur de nombres aleatoires */
    srand((unsigned) time(&t));

    /* Ecran debut*/
    update();
    printf("===============================\n");
    printf("======  TAMAGOSHI-VACHE  ======\n");
    printf("===============================\n\n");
    printf("Nourris la vache pour qu'elle survive le plus longtemps possible !\n");
    printf("- Trop peu de nourriture : elle meurt de faim.\n");
    printf("- Trop de nourriture     : elle meurt de suralimentation.\n");
    printf("- Tu ne vois jamais sa sante exacte, observe son etat !\n\n");
    printf("Appuie sur Entree pour commencer...");
    while (getchar() != '\n') { }

    
    /* Boucle principale : tant que la vache est en vie */
    while ((etat = etat_sante(fitness)) != BYEBYELIFE) {
        update();
        printf("=========  TOUR %d  =========\n\n", duree_de_vie + 1);

        affiche_vache(etat);
        affiche_message(etat);
        affiche_stock();

        lunchfood = demande_lunchfood();

        /* Mises a jour : stock et fitness*/
        stock_update(lunchfood);
        fitness_update(lunchfood);

        duree_de_vie++;
    }

    /* Sortie de boucle = vache decedee : on affiche le score final */
    affiche_score(duree_de_vie);
    return 0;
}
