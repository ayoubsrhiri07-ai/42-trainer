"""Cours « fonction par fonction » du projet ft_printf (partie 4). Meme format que func_courses.py."""
from .func_courses import fn

fn("ft_print_char", "Écrit un caractère sur la sortie standard et renvoie 1 (brique de `%c`).",
   [(3, 3, "Reçoit un `int` (avec `va_arg`, un `char` arrive toujours en `int`) et renvoie le **nombre de caractères écrits**."),
    (5, 5, "`ch` : une vraie variable d'un octet, car `write` a besoin d'une **adresse**."),
    (7, 7, "On garde l'octet de poids faible : `(unsigned char)c`. `321` devient `65` (`'A'`), comme le vrai `printf`."),
    (8, 8, "`write(1, &ch, 1)` écrit 1 octet sur le fd 1 (l'écran) et renvoie **1**, ou **-1** en cas d'erreur : on le renvoie tel quel.")],
   cases=["`ft_print_char('a')` → écrit `a`, renvoie 1.", "`ft_print_char(0)` → écrit l'octet nul, renvoie 1.", "`ft_print_char(321)` → écrit `A`."],
   pitfalls=["`write(1, c, 1)` : `c` est un nombre, pas une adresse → crash.", "`write(1, &c, 1)` avec `c` un `int` marche sur PC (petit-boutiste) mais n'est pas propre."])

fn("ft_print_str", "Écrit une chaîne et renvoie sa longueur ; `NULL` → `(null)` (brique de `%s`).",
   [(3, 3, "Reçoit la chaîne, renvoie le nombre de caractères écrits."),
    (5, 5, "`len` : la longueur, qui sera aussi la valeur de retour."),
    (7, 8, "**Cas `NULL`** : le vrai `printf` affiche `(null)` (6 caractères). On le teste **avant** de lire `s[0]`."),
    (9, 11, "On compte les caractères jusqu'au `'\\0'` (c'est un `ft_strlen`)."),
    (12, 12, "Un **seul** `write` pour toute la chaîne ; il renvoie `len`.")],
   cases=["`ft_print_str(\"salut\")` → renvoie 5.", "`ft_print_str(\"\")` → n'écrit rien, renvoie 0.", "`ft_print_str(NULL)` → `(null)`, renvoie 6."],
   pitfalls=["Oublier le cas `NULL` : segfault.", "Renvoyer 0 au lieu de la longueur : le total de `ft_printf` sera faux."])

fn("ft_print_nbr", "Écrit un `int` en base 10 et renvoie le nombre de caractères, signe compris (brique de `%d` / `%i`).",
   [(3, 3, "Reçoit un `int`, renvoie le nombre de caractères écrits."),
    (5, 6, "`nb` en `long long` pour `INT_MIN` ; `count` additionne ce qui est écrit."),
    (8, 9, "On copie `n` dans `nb` et le compteur part de 0."),
    (10, 14, "Négatif : on écrit `'-'` (et on le **compte**), puis on continue avec la valeur positive."),
    (15, 16, "**Récursion** : on écrit d'abord les chiffres de gauche (`nb / 10`) et on ajoute ce qu'ils ont écrit."),
    (17, 17, "Puis le dernier chiffre : `nb % 10 + '0'`."),
    (18, 18, "On renvoie le total.")],
   cases=["`ft_print_nbr(42)` → `42`, renvoie 2.", "`ft_print_nbr(-42)` → `-42`, renvoie 3.", "`ft_print_nbr(-2147483648)` → renvoie 11."],
   trace="ft_print_nbr(-42) : ecrit '-' (count=1), nb = 42\n   ft_print_nbr(4) : ecrit '4' -> renvoie 1   (count=2)\n   ecrit '2'                               (count=3)\n-> renvoie 3",
   pitfalls=["Oublier de compter le `'-'`.", "Faire `nb = -n` avec `n` un `int` : `INT_MIN` déborde."])

fn("ft_print_unsigned", "Écrit un `unsigned int` en base 10 (brique de `%u`).",
   [(3, 3, "Reçoit un `unsigned int` : jamais négatif, donc pas de signe."),
    (5, 5, "`count` : le nombre de chiffres écrits."),
    (7, 7, "Départ à 0."),
    (8, 9, "Récursion : les chiffres de gauche d'abord."),
    (10, 10, "Le dernier chiffre."),
    (11, 11, "On renvoie le total.")],
   cases=["`ft_print_unsigned(42)` → `42`, renvoie 2.", "`ft_print_unsigned(-1)` → `4294967295` (le -1 devient `UINT_MAX`)."],
   pitfalls=["Lire l'argument de `%u` en `int` : -1 s'afficherait `-1`."])

fn("ft_print_hex", "Écrit un nombre en base 16, minuscules ou majuscules (brique de `%x`, `%X`, `%p`).",
   [(3, 3, "`unsigned long long` : assez grand pour une adresse 64 bits. `upper` choisit les majuscules."),
    (5, 6, "`base` : les 16 chiffres ; `count` : le nombre de chiffres écrits."),
    (8, 10, "Minuscules par défaut ; majuscules si `upper` est non nul."),
    (11, 13, "Récursion : si `n >= 16`, on écrit d'abord `n / 16`."),
    (14, 14, "Le dernier chiffre : `base[n % 16]` (0 à 15 → `'0'` à `'f'`)."),
    (15, 15, "On renvoie le total.")],
   cases=["`ft_print_hex(255, 0)` → `ff`.", "`ft_print_hex(255, 1)` → `FF`.", "`ft_print_hex(0, 0)` → `0`."],
   trace="ft_print_hex(255) : 255 >= 16 -> ft_print_hex(15) -> ecrit 'f'\nretour : base[255 % 16] = base[15] = 'f'   -> \"ff\", renvoie 2",
   pitfalls=["Utiliser `unsigned int` : une adresse 64 bits serait coupée.", "Oublier `n >= 16` : récursion infinie."])

fn("ft_print_ptr", "Écrit une adresse comme `%p` : `0x` + hexa minuscule, ou `(nil)` pour `NULL`.",
   [(3, 3, "Reçoit n'importe quel pointeur (`void *`)."),
    (5, 6, "`NULL` : le `printf` de Linux affiche `(nil)` (sur Mac : `0x0`). La moulinette est sous Linux."),
    (7, 7, "Sinon : `0x` (2 caractères) **plus** l'adresse en hexa. On convertit le pointeur en nombre avec `(unsigned long long)p`.")],
   cases=["`ft_print_ptr(NULL)` → `(nil)`, renvoie 5.", "`ft_print_ptr((void *)255)` → `0xff`, renvoie 4."],
   pitfalls=["Oublier d'ajouter les 2 caractères de `0x` au retour.", "Écrire en majuscules."])

fn("ft_printf", "Recode `printf` : parcourt le format, écrit le texte, et confie chaque conversion à la bonne brique.",
   [(3, 3, "`ft_convert` : un aiguillage. Elle reçoit la lettre de conversion et **l'adresse** de la liste d'arguments (`va_list *`). `static` : elle n'est visible que dans ce fichier."),
    (5, 6, "`%c` : l'argument est lu en `int` (un `char` est promu en `int`)."),
    (7, 8, "`%s` : un `char *`."),
    (9, 10, "`%p` : un `void *`."),
    (11, 12, "`%d` et `%i` : la même chose, un `int`."),
    (13, 14, "`%u` : un `unsigned int`."),
    (15, 16, "`%x` et `%X` : un `unsigned int` ; `c == 'X'` vaut 1 pour les majuscules."),
    (17, 18, "`%%` : on écrit un `%`, sans lire d'argument."),
    (19, 19, "Conversion inconnue : on recopie `%` et la lettre."),
    (22, 22, "Le prototype du sujet. `...` : nombre d'arguments variable."),
    (24, 26, "`ap` : le curseur sur les arguments ; `count` : le total ; `i` : la position dans le format."),
    (28, 28, "`va_start` place le curseur juste après `format` (le dernier paramètre nommé)."),
    (29, 30, "Compteur et position à 0."),
    (31, 32, "On parcourt le format jusqu'au `'\\0'`."),
    (33, 37, "Un `%` suivi d'une lettre : on avance sur la lettre et on appelle l'aiguillage, en ajoutant ce qu'il a écrit."),
    (38, 39, "Un caractère normal : on l'écrit."),
    (40, 41, "Caractère suivant."),
    (42, 42, "`va_end` : obligatoire, il ferme la liste."),
    (43, 43, "On renvoie le nombre **total** de caractères écrits, comme `printf`.")],
   cases=["`ft_printf(\"%s a %d ans\", \"Ali\", 20)` → renvoie 12.", "`ft_printf(\"%%\")` → `%`, renvoie 1.", "`ft_printf(\"\")` → renvoie 0."],
   trace="ft_printf(\"x=%d\\n\", 42)\n'x' -> ecrit (1)   '=' -> ecrit (2)\n'%' + 'd' -> va_arg(int) = 42 -> \"42\" (4)\n'\\n' -> ecrit (5)    -> renvoie 5",
   pitfalls=["Lire avec le mauvais type dans `va_arg` : valeurs fausses ou crash.", "Passer `ap` (une copie) au lieu de `&ap` : le curseur n'avance pas pareil partout.",
             "Oublier `va_end`.", "Oublier `i++` après la lettre de conversion : elle serait réécrite."])
