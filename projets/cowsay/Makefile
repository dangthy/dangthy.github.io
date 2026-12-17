# =============================================================
# Makefile - Projet Cowsay (INF203)
# Compile tous les programmes C du projet :
#   - C/newcowfinal.c       -> C/newcow
#   - C/wildcow.c           -> C/wildcow
#   - C/reading_cow.c       -> C/reading_cow
#   - automate/tamagoshi_cow.c -> automate/tamagoshi_cow
# =============================================================

CC      = clang
CFLAGS  = -Wall -g

TARGETS = C/newcow C/wildcow C/reading_cow automate/tamagoshi_cow

all: $(TARGETS)


C/newcow: C/newcowfinal.c
	$(CC) $(CFLAGS) -o $@ $^

C/wildcow: C/wildcow.c
	$(CC) $(CFLAGS) -o $@ $^

C/reading_cow: C/reading_cow.c
	$(CC) $(CFLAGS) -o $@ $^

automate/tamagoshi_cow: automate/tamagoshi_cow.c
	$(CC) $(CFLAGS) -o $@ $^
