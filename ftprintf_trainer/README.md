# Trainer ft_printf

7 exos, du plus simple au projet complet. Chaque exo est corrigé
contre le **vrai printf** : même affichage, même valeur de retour.

## Utilisation (Linux / Mac / machines 42)

```sh
chmod +x trainer.sh
./trainer.sh            # liste des exos + progression
./trainer.sh sujet 1    # lire le sujet 1
# écrire ton code dans rendu/01_ft_putchar/ft_putchar.c
./trainer.sh test 1     # correction
./trainer.sh exam       # un exo au hasard, comme à l'examen
./trainer.sh projet     # tester ../ftprintf (ton vrai projet)
./trainer.sh reset      # tout recommencer
```

## Parcours

| # | Exo | Ce que tu apprends |
|---|-----|--------------------|
| 1 | ft_putchar | write + valeur de retour |
| 2 | ft_putstr | compter, cas NULL |
| 3 | ft_putnbr | récursion, INT_MIN |
| 4 | ft_putnbr_base | une fonction pour %u %x %X |
| 5 | ft_putptr | %p, cast d'adresse |
| 6 | ft_printf exam | va_list, %s %d %x (sujet d'examen) |
| 7 | ft_printf full | le projet entier |

Lis `LECONS.md` avant de commencer.

Règle : un exo réussi = refais-le le lendemain **sans regarder**.
Quand tu fais 6 et 7 de tête en moins d'1 h, tu es prêt.

Note : sur Mac, `%p` de NULL donne `0x0` (pas `(nil)`) : le trainer compare
au printf de ta machine, donc ça reste juste partout.
