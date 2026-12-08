# Les bases de ft_printf

## 1. Fonction variadique

`int ft_printf(const char *format, ...);` : le `...` = nombre d'arguments inconnu.

```c
#include <stdarg.h>

int somme(int n, ...)
{
	va_list	ap;          // le "curseur" sur les arguments
	int		total;

	va_start(ap, n);     // démarre après le dernier paramètre nommé
	total = 0;
	while (n--)
		total += va_arg(ap, int);   // lit le suivant, AVEC SON TYPE
	va_end(ap);          // toujours fermer
	return (total);
}
```

- `va_arg` ne sait pas le type : c'est **toi** qui le donnes.
- `char` et `short` sont promus en `int` : `%c` -> `va_arg(ap, int)`.
- Pour passer `ap` à une autre fonction, passe `&ap` (`va_list *`).
- `va_copy` : seulement si tu dois relire les arguments deux fois (pas utile ici).

## 2. Le type à lire pour chaque conversion

| Conv | va_arg | Affichage |
|------|--------|-----------|
| %c | int | 1 caractère |
| %s | char * | "(null)" si NULL |
| %p | void * | "0x" + hexa, "(nil)" si NULL (Linux) |
| %d %i | int | base 10 signée |
| %u | unsigned int | base 10 |
| %x %X | unsigned int | base 16 min / maj |
| %% | rien | "%" |

## 3. La valeur de retour

printf retourne le **nombre de caractères écrits**. Donc chaque helper
retourne ce qu'il a écrit, et ft_printf additionne. Si `write` rend -1,
on retourne -1.

## 4. Les nombres : une seule fonction

```c
int	ft_putnbr_base(unsigned long n, char *base)   // base = "0123456789abcdef"
{
	// 1. si n >= taille_base : ft_putnbr_base(n / taille_base, base)
	// 2. écrire base[n % taille_base]
}
```
La récursion écrit d'abord les chiffres de gauche. Pas de tableau, pas de malloc.

- %u  -> base "0123456789"
- %x  -> "0123456789abcdef", %X -> "0123456789ABCDEF"
- %p  -> "0x" + base 16 de `(unsigned long)ptr`
- %d  -> si négatif : écrire '-', puis `-(long)n` (sinon INT_MIN déborde)

## 5. La boucle principale

```
pour chaque caractère du format :
    si '%' : regarder le suivant -> appeler la bonne fonction
    sinon  : écrire le caractère
    ajouter le retour au total
```

## 6. Makefile + ar

```make
$(NAME): $(OBJS)
	ar rcs $(NAME) $(OBJS)   # r = ajouter/remplacer, c = créer, s = index
```
`libtool` interdit. Règles obligatoires : `all clean fclean re` + `$(NAME)`.
Vérifie qu'il ne relink pas : 2e `make` -> "Nothing to be done".

## 7. Pièges de soutenance

- `printf("%s", NULL)` -> `(null)` ; `printf("%p", NULL)` -> `(nil)`.
- `printf("%d", INT_MIN)`, `printf("%u", -1)`, `printf("%x", -1)`.
- `ft_printf("%")` tout seul : printf rend -1 -> fais pareil.
- Norme : 25 lignes / fonction, 5 fonctions / fichier, 4 paramètres, 5 variables.
- Modif en soutenance possible : ex. ajouter `%b` (binaire) -> une ligne
  avec `ft_putnbr_base(n, "01")`. Sois prêt à le faire.
