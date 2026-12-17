#include <stdio.h>
#include <string.h>
#include <unistd.h>  /* pour sleep */

#define MAX_TEXT 256

/* Efface l'ecran et repositionne le curseur en haut a gauche */
void update() { printf("\033[H\033[J"); }

/* Affiche la bulle de texte au-dessus de la vache.
   'texte' contient les caracteres deja avales.
   La largeur de la bulle s'adapte dynamiquement. */
void affiche_bulle(char *texte) {
    int len = strlen(texte);
    int width = len > 0 ? len : 1;  /* largeur minimale = 1 */
    int i;

    /* Ligne du dessus */
    printf(" ");
    for (i = 0; i < width + 2; i++) printf("_");
    printf("\n");

    /* Contenu : texte aligne a gauche dans la bulle */
    printf("< %-*s >\n", width, texte);

    /* Ligne du dessous */
    printf(" ");
    for (i = 0; i < width + 2; i++) printf("-");
    printf("\n");
}

/* Affiche la vache en train de lire :
   - 'texte' : caracteres deja avales (dans la bulle)
   - 'current' : caractere en cours de lecture (dans la gueule / langue)  */
void affiche_vache_reading(char *texte, char current) {
    affiche_bulle(texte);
    printf("  \\   ^__^\n");
    printf("   \\  (oo)\\_______\n");
    printf("      (__)\\       )\\/\\\n");
    /* Le caractere courant apparait dans la gueule de la vache */
    printf("      %c  ||----w |\n", current);
    printf("         ||     ||\n");
}

int main(int argc, char *argv[]) {
    FILE *f;
    char buffer[MAX_TEXT] = "";  /* texte deja avale */
    int c;
    int len;

    /* Ouverture du fichier passe en argument, ou stdin par defaut */
    if (argc < 2 || strcmp(argv[1], "-") == 0) {
        f = stdin;
    } else {
        f = fopen(argv[1], "r");
        if (!f) {
            fprintf(stderr, "Erreur : impossible d'ouvrir '%s'\n", argv[1]);
            return 1;
        }
    }

    /* Affichage initial : vache vide, gueule fermee */
    update();
    affiche_vache_reading("", ' ');
    fflush(stdout);
    usleep(300000);  /* pause initiale courte */

    /* Lecture caractere par caractere */
    while ((c = fgetc(f)) != EOF) {
        /* On remplace les sauts de ligne par un espace */
        if (c == '\n') c = ' ';

        /* Affiche le caractere courant dans la gueule de la vache */
        update();
        affiche_vache_reading(buffer, (char)c);
        fflush(stdout);
        usleep(150000);  /* 150ms par caractere */

        /* Avale le caractere : on l'ajoute au buffer */
        len = strlen(buffer);
        if (len < MAX_TEXT - 1) {
            buffer[len]   = (char)c;
            buffer[len+1] = '\0';
        }
    }

    /* Affichage final : tous les caracteres dans la bulle, gueule vide */
    update();
    affiche_vache_reading(buffer, ' ');
    printf("\n");
    fflush(stdout);

    if (f != stdin) fclose(f);
    return 0;
}
