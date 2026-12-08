"""Explications approfondies des cours ft_printf (voir func_deep.py)."""
from .func_deep import deep

deep("ft_print_char", 3, "Toutes les briques de ft_printf renvoient **combien elles ont écrit**. C'est ce qui permet à `ft_printf` de renvoyer le total, comme le vrai `printf`.")
deep("ft_print_char", 5, "`write(fd, adresse, taille)` lit des octets à une adresse. Il faut donc un octet rangé quelque part : la variable `ch`.")
deep("ft_print_char", 7, "Le cast garde les 8 bits de poids faible : `321 = 256 + 65`, il reste `65`, c'est-à-dire `'A'`.")
deep("ft_print_char", 8, "Le retour de `write` vaut déjà ce qu'on veut renvoyer : 1 si l'octet est écrit, -1 sinon.")

deep("ft_print_str", 3, "Même idée que `ft_putstr_fd`, mais sur le fd 1 et avec une valeur de retour.")
deep("ft_print_str", 5, "`int` suffit : le retour de `ft_printf` est un `int`.")
deep("ft_print_str", 7, "`printf(\"%s\", NULL)` est indéfini en C, mais la glibc (Linux) affiche `(null)`. La moulinette compare à la glibc : on fait pareil.")
deep("ft_print_str", 9, "Boucle de base de toutes les fonctions `str*` : on avance tant que le caractère n'est pas `'\\0'`.")
deep("ft_print_str", 12, "Un seul appel système au lieu d'un `write` par caractère : plus rapide, même résultat.")

deep("ft_print_nbr", 3, "C'est `ft_putnbr_fd` de ta libft, avec un compteur en plus.")
deep("ft_print_nbr", 5, "`-(-2147483648)` = `2147483648` ne tient pas dans un `int` (max `2147483647`). Dans un `long long`, si.")
deep("ft_print_nbr", 8, "Conversion sans perte `int` → `long long`.")
deep("ft_print_nbr", 10, "Le `'-'` est un caractère écrit : il compte dans le retour (`-42` → 3).")
deep("ft_print_nbr", 15,
     "Pour écrire 123 : d'abord 12, puis 3. Chaque appel renvoie ce qu'il a écrit, et on additionne :\n"
     "print_nbr(123) -> print_nbr(12) -> print_nbr(1) -> '1' renvoie 1\n"
     "                                 <- '2' : 1 + 1 = 2\n"
     "               <- '3' : 2 + 1 = 3")
deep("ft_print_nbr", 17, "`nb % 10` donne le dernier chiffre (0 à 9) ; `+ '0'` le transforme en caractère.")
deep("ft_print_nbr", 18, "`count` = signe + tous les chiffres.")

deep("ft_print_unsigned", 3, "`printf(\"%u\", -1)` : le -1 est lu comme `unsigned int`, donc `4294967295`. C'est le type de l'argument qui décide, pas sa valeur.")
deep("ft_print_unsigned", 5, "Même compteur que `ft_print_nbr`.")
deep("ft_print_unsigned", 7, "Aucun chiffre écrit pour l'instant.")
deep("ft_print_unsigned", 8, "Pas de cas négatif, pas besoin de `long long` : `n / 10` tient toujours.")
deep("ft_print_unsigned", 10, "`n % 10 + '0'` : le chiffre des unités en caractère.")
deep("ft_print_unsigned", 11, "Le nombre de chiffres.")

deep("ft_print_hex", 3, "Une seule fonction pour 3 conversions : `%x` (upper = 0), `%X` (upper = 1) et `%p` (upper = 0, avec `0x` devant).")
deep("ft_print_hex", 5, "La base est une chaîne : `base[11]` vaut `'b'`. Pas besoin de calcul pour les lettres.")
deep("ft_print_hex", 8, "On choisit la chaîne une fois, puis tout le reste est commun.")
deep("ft_print_hex", 11,
     "Même principe que la base 10, avec 16 :\n"
     "255 / 16 = 15 reste 15  ->  'f' 'f'\n"
     "4096 / 16 = 256, 256 / 16 = 16, 16 / 16 = 1  ->  \"1000\"")
deep("ft_print_hex", 14, "`n % 16` est entre 0 et 15 : un indice valide dans `base`.")
deep("ft_print_hex", 15, "Le nombre de chiffres hexa écrits.")

deep("ft_print_ptr", 3, "Une adresse est un nombre : on l'affiche en hexa, comme `%x`, mais sur 64 bits.")
deep("ft_print_ptr", 5, "Seul cas spécial : `NULL`. 5 caractères pour `(nil)`.")
deep("ft_print_ptr", 7, "On additionne les deux retours : 2 pour `0x` + le nombre de chiffres. `0xff` → 4.")

deep("ft_printf", 3, "Séparer l'aiguillage de la boucle garde chaque fonction sous 25 lignes (norme).")
deep("ft_printf", 5, "En C, les arguments `char` et `short` d'une fonction variadique sont **promus en `int`**. `va_arg(*ap, char)` est donc faux.")
deep("ft_printf", 7, "On donne directement le pointeur à `ft_print_str`, qui gère `NULL`.")
deep("ft_printf", 9, "Le pointeur part tel quel vers `ft_print_ptr`.")
deep("ft_printf", 11, "`%d` et `%i` ne diffèrent que dans `scanf`. Dans `printf`, c'est identique.")
deep("ft_printf", 13, "Le type lu change tout : -1 lu en `unsigned int` donne 4294967295.")
deep("ft_printf", 15, "`c == 'X'` est une comparaison : elle vaut 1 (vrai) ou 0 (faux), exactement le `upper` attendu.")
deep("ft_printf", 17, "`%%` ne consomme **aucun** argument.")
deep("ft_printf", 19, "Comportement indéfini pour le sujet ; recopier `%` et la lettre est le plus prévisible.")
deep("ft_printf", 22, "`...` : la fonction ne connaît ni le nombre ni le type des arguments. C'est le format qui les indique.")
deep("ft_printf", 24, "`va_list` est le type du curseur sur les arguments variables (inclus par `<stdarg.h>`).")
deep("ft_printf", 28, "Sans `va_start`, `va_arg` lirait n'importe quoi.")
deep("ft_printf", 29, "Le total commence à 0 : `ft_printf(\"\")` renvoie 0.")
deep("ft_printf", 31, "Boucle classique sur une chaîne.")
deep("ft_printf", 33,
     "On passe `&ap` (l'adresse) : `ft_convert` avance le **même** curseur. La norme interdit aussi de passer un `va_list` par valeur puis de le réutiliser.\n"
     "format : \"a%db\"\n"
     "i=0 'a' -> ecrit\n"
     "i=1 '%' -> i=2 'd' -> convert('d', &ap)\n"
     "i=3 'b' -> ecrit",
     "Le test `format[i + 1]` évite de lire après le `'\\0'` si le format se termine par `%`.")
deep("ft_printf", 38, "Le `else if` saute un `%` isolé en fin de format (le vrai `printf` renvoie -1 dans ce cas : comportement indéfini).")
deep("ft_printf", 40, "Après une conversion, `i` est sur la lettre : ce `i++` passe au caractère suivant.")
deep("ft_printf", 42, "`va_end` libère ce que `va_start` a préparé (obligatoire selon la norme C).")
deep("ft_printf", 43, "Le vrai `printf` renvoie aussi le nombre de caractères écrits : c'est ce que la moulinette compare.")
