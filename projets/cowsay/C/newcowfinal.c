#include <stdio.h>
#include <string.h>
#include <stdlib.h>  /* pour atoi */

/* Affiche une ligne, en miroir si mirror == 1 */
/* max_len est utilise pour aligner correctement le miroir */
void affiche_ligne(char *s, int mirror, int max_len) {
    int i;
    int len = strlen(s);

    if (!mirror) {
        printf("%s\n", s);
    } else {
        /* Padding pour aligner a droite */
        for (i = 0; i < max_len - len; i++)
            printf(" ");
        /* Affichage inverse avec remplacement des caracteres directionnels */
        for (i = len - 1; i >= 0; i--) {
            char c = s[i];
            if      (c == '(')  printf(")");
            else if (c == ')')  printf("(");
            else if (c == '/')  printf("\\");
            else if (c == '\\') printf("/");
            else if (c == '<')  printf(">");
            else if (c == '>')  printf("<");
            else if (c == '[')  printf("]");
            else if (c == ']')  printf("[");
            else if (c == '}')  printf("{");
            else if (c == '{')  printf("}");
            else                printf("%c", c);
        }
        printf("\n");
    }
}

/* Affiche la vache avec les yeux, la langue, et une queue de longueur 'tail' */
void affiche_vache(char e1, char e2, char t1, char t2, int mirror, int tail) {
    int i, n, max_len = 0;
    char lignes[30][100];

    if (tail < 0) tail = 0;
    if (tail > 10) tail = 10;  /* limite raisonnable */
    n = 5;

    /* Construction de la queue : )\/\/\/\  (tail repetitions de \/) */
    /* base : )\/\  puis chaque unite ajoute \/ avant le \ final  */
    char queue[50] = ")";
    for (i = 0; i <= tail; i++)
        strcat(queue, "\\/");
    strcat(queue, "\\");

    /* Corps de la vache */
    sprintf(lignes[0], " \\   ^__^");
    sprintf(lignes[1], "  \\  (%c%c)\\_______", e1, e2);
    sprintf(lignes[2], "     (__)\\       %s", queue);
    sprintf(lignes[3], "      %c%c ||----w |", t1, t2);
    sprintf(lignes[4], "         ||     ||");

    /* Calcul de la longueur maximale pour l'alignement miroir */
    for (i = 0; i < n; i++) {
        int len = strlen(lignes[i]);
        if (len > max_len) max_len = len;
    }
    for (i = 0; i < n; i++)
        affiche_ligne(lignes[i], mirror, max_len);
}

/* Affiche le chat avec un seul oeil (e1) et une seule langue (t1) */
void affiche_chat(char e1, char e2, char t1, char t2, int mirror) {
    int i, n = 13, max_len = 0;
    char lignes[13][100];

    sprintf(lignes[0],  "                     |\\ /\\");
    sprintf(lignes[1],  "     __              |,\\(_\\");
    sprintf(lignes[2],  "    ( (              |\\,`   `-^");
    sprintf(lignes[3],  "    \\ \\             :    `%c'   )", e1);
    sprintf(lignes[4],  "     \\ \\            :    %c     ;", t1);
    sprintf(lignes[5],  "      \\ \\             `-.   ,'");
    sprintf(lignes[6],  "       \\ \\ ____________,'  (");
    sprintf(lignes[7],  "        ; '                ;");
    sprintf(lignes[8],  "        \\                 /___,-.");
    sprintf(lignes[9],  "         `,    ,_____|  ;'_____,'");
    sprintf(lignes[10], "       ,-' \\  :      | :");
    sprintf(lignes[11], "      ( .-' \\ `.__   | |");
    sprintf(lignes[12], "       \\__)  `.__,'  |__)");

    /* Calcul de la longueur maximale pour l'alignement miroir */
    for (i = 0; i < n; i++) {
        int len = strlen(lignes[i]);
        if (len > max_len) max_len = len;
    }
    for (i = 0; i < n; i++)
        affiche_ligne(lignes[i], mirror, max_len);
}

/* Affiche le poisson avec un seul oeil (e1) et une seule langue (t1) */
void affiche_poisson(char e1, char e2, char t1, char t2, int mirror) {
    int i, n = 7, max_len = 0;
    char lignes[7][100];

    sprintf(lignes[0], "         _,'_(");
    sprintf(lignes[1], "     ,-'     `-.");
    sprintf(lignes[2], "   ,'            \\  ,-')");
    sprintf(lignes[3], "  /(%c)  ,-.       `'  /", e1);
    sprintf(lignes[4], "  %c    )_.'       ,.  \\", t1);
    sprintf(lignes[5], "  `-._         _,-' `-.'");
    sprintf(lignes[6], "      `-( \\---'");

    /* Calcul de la longueur maximale pour l'alignement miroir */
    for (i = 0; i < n; i++) {
        int len = strlen(lignes[i]);
        if (len > max_len) max_len = len;
    }
    for (i = 0; i < n; i++)
        affiche_ligne(lignes[i], mirror, max_len);
}

int main(int argc, char *argv[]) {
    /* Valeurs par defaut */
    char eye1 = 'o', eye2 = 'o';
    char tong1 = ' ', tong2 = ' ';
    char animal[20] = "vache";
    int mirror = 0;
    int tail = 0;
    int eyes_set = 0;  /* 1 si l'utilisateur a fourni -e */
    int i;

    for (i = 1; i < argc; i++) {
        /* Option -e ou --eyes : chaine de 2 caracteres pour les yeux */
        if ((strcmp(argv[i], "-e") == 0 || strcmp(argv[i], "--eyes") == 0)
                && i + 1 < argc && strlen(argv[i+1]) == 2) {
            eye1 = argv[i+1][0];
            eye2 = argv[i+1][1];
            eyes_set = 1;
            i++;

        /* Option -T ou --tongue : chaine de 2 caracteres pour la langue */
        } else if ((strcmp(argv[i], "-T") == 0 || strcmp(argv[i], "--tongue") == 0)
                && i + 1 < argc && strlen(argv[i+1]) == 2) {
            tong1 = argv[i+1][0];
            tong2 = argv[i+1][1];
            i++;

        /* Option -f ou --file : choix de l'animal */
        } else if ((strcmp(argv[i], "-f") == 0 || strcmp(argv[i], "--file") == 0)
                && i + 1 < argc) {
            strncpy(animal, argv[i+1], 19);
            animal[19] = '\0';
            i++;

        /* Option -m ou --mirror : affichage en miroir */
        } else if (strcmp(argv[i], "-m") == 0 || strcmp(argv[i], "--mirror") == 0) {
            mirror = 1;

        /* Option -t ou --tail : longueur de la queue (entier >= 0) */
        } else if ((strcmp(argv[i], "-t") == 0 || strcmp(argv[i], "--tail") == 0)
                && i + 1 < argc) {
            tail = atoi(argv[i+1]);
            i++;

        /* Argument invalide : on affiche l'usage */
        } else {
            printf("Usage : %s [-e XX] [-T XX] [-f animal] [-m] [-t N]\n", argv[0]);
            printf("Animaux disponibles : vache, chat, poisson\n");
            printf("  -t N  allonge la queue de la vache de N lignes\n");
            return 1;
        }
    }

    /* Oeil par defaut du chat : '-' (si l'utilisateur n'a pas fourni -e) */
    if (strcmp(animal, "chat") == 0 && !eyes_set)
        eye1 = '-';

    /* Affichage selon l'animal choisi */
    if      (strcmp(animal, "chat")    == 0) affiche_chat(eye1, eye2, tong1, tong2, mirror);
    else if (strcmp(animal, "poisson") == 0) affiche_poisson(eye1, eye2, tong1, tong2, mirror);
    else if (strcmp(animal, "vache")   == 0) affiche_vache(eye1, eye2, tong1, tong2, mirror, tail);
    else {
        printf("Animal inconnu : %s\n", animal);
        printf("Animaux disponibles : vache, chat, poisson\n");
        return 1;
    }
    return 0;
}
