#include <stdio.h>
#include <string.h>
#include <unistd.h>

/* Efface l'ecran et repositionne le curseur en haut a gauche */
void update() { printf("\033[H\033[J"); }

/* Positionne le curseur a la colonne x, ligne y du terminal */
void gotoxy(int x, int y) { printf("\033[%d;%dH", y, x); }

/* Affiche la vache a la position (x, y) */
void affiche_vache_at(int x, int y, char e1, char e2, char t1, char t2) {
    gotoxy(x, y);   printf(" \\   ^__^");
    gotoxy(x, y+1); printf("  \\  (%c%c)\\_______", e1, e2);
    gotoxy(x, y+2); printf("     (__)\\       )\\/\\");
    gotoxy(x, y+3); printf("      %c%c ||----w |", t1, t2);
    gotoxy(x, y+4); printf("         ||     ||");
}

/* Affiche une bulle de texte a la position (x, y) */
void affiche_bulle_at(int x, int y, char *texte) {
    int len = strlen(texte);
    int i;

    gotoxy(x, y);
    printf(" ");
    for (i = 0; i < len + 2; i++) printf("_");

    gotoxy(x, y+1);
    printf("< %s >", texte);

    gotoxy(x, y+2);
    printf(" ");
    for (i = 0; i < len + 2; i++) printf("-");
}

int main() {
    int x, i;
    int ligne  = 10;  /* ligne ou marche la vache */
    int nb_pas = 35;  /* distance parcourue */

    /* ── Phase 1 : la vache marche vers la droite ── */
    for (x = 1; x <= nb_pas; x++) {
        update();
        /* Clignement des yeux toutes les 5 etapes */
        if ((x / 5) % 2 == 0)
            affiche_vache_at(x, ligne, 'o', 'o', ' ', ' ');
        else
            affiche_vache_at(x, ligne, '-', '-', ' ', ' ');
        fflush(stdout);
        usleep(110000);
    }

    /* ── Phase 2 : la vache s'arrete et est surprise ── */
    for (i = 0; i < 5; i++) {
        update();
        affiche_vache_at(nb_pas, ligne, 'O', 'O', ' ', ' ');
        /* Points d'exclamation qui clignotent */
        if (i % 2 == 0) {
            gotoxy(nb_pas + 13, ligne - 1);
            printf("! ! !");
        }
        fflush(stdout);
        usleep(350000);
    }

    /* ── Phase 3 : la vache rit (tremblement + langue) ── */
    for (i = 0; i < 8; i++) {
        update();
        /* Tremblement : alternance gauche/droite */
        int shake = (i % 2 == 0) ? 0 : 1;
        affiche_vache_at(nb_pas + shake, ligne, '^', '^', 'U', ' ');
        gotoxy(nb_pas + 13, ligne - 1);
        printf("Ha Ha Ha !");
        fflush(stdout);
        usleep(220000);
    }

    /* ── Phase 4 : disparition ── */
    update();
    fflush(stdout);
    usleep(700000);

    /* ── Phase 5 : reapparition ailleurs avec Boooo ── */
    int new_x = 5;
    int new_y = 3;
    update();
    affiche_bulle_at(new_x, new_y, "Boooo !");
    affiche_vache_at(new_x, new_y + 3, 'o', 'o', ' ', ' ');
    /* Curseur en bas pour ne pas couper l'affichage */
    gotoxy(1, new_y + 10);
    fflush(stdout);

    return 0;
}
