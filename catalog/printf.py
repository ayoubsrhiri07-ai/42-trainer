"""Projet ft_printf (partie 4) : les briques (une par conversion) puis ft_printf lui-meme.
Les fonctions ecrivent sur la sortie standard (fd 1) : les tests redirigent fd 1 vers un tube,
puis comparent ce qui a ete ecrit ET la valeur de retour."""
from functools import partial

from ._util import ex as _ex

ex = partial(_ex, part=4, includes='#include "ft_printf.h"\n')
EXERCISES = []
add = EXERCISES.append

# Briques communes des tests (chaque test est compile seul, on les recopie).
COMMON = r'''
#include <unistd.h>
#include "ft_printf.h"

static int	g_ret;
static int	g_len;
static char	g_out[4096];

/* lance l'appel avec fd 1 redirige vers un tube : g_out = ce qui a ete ecrit, g_ret = retour */
#define CAP(call) do { int fd_; int sv_; fflush(stdout); fd_ = cap_open(); \
	sv_ = dup(1); dup2(fd_, 1); g_ret = (call); dup2(sv_, 1); close(sv_); \
	g_len = cap_read(g_out, (int)sizeof(g_out)); } while (0)

static int	same(const char *exp, int len)
{
	return (g_ret == len && g_len == len && memcmp(g_out, exp, len) == 0);
}

/* verifie l'affichage ET la valeur de retour (= nombre de caracteres ecrits) */
#define T(desc, exp, call) do { check_begin(desc); CAP(call); \
	check_end(same(exp, (int)strlen(exp)), __LINE__); } while (0)
#define TL(desc, exp, len, call) do { check_begin(desc); CAP(call); \
	check_end(same(exp, len), __LINE__); } while (0)

static const char	*ptr_hex(void *p)
{
	static char	b[64];

	if (!p)
		return ("(nil)");
	snprintf(b, sizeof(b), "0x%llx", (unsigned long long)(size_t)p);
	return (b);
}
'''

ALLOWED = ["write", "malloc", "free"]
NOTE_OUT = "Le test vérifie **ce qui est affiché** et **la valeur de retour** (le nombre de caractères écrits)."

add(ex("int ft_print_char(int c)", 1,
       "Affiche un caractère et renvoie 1 (brique de `%c`).",
       ["Écrit le caractère `c` sur la sortie standard (fd 1).",
        "Renvoie le nombre de caractères écrits : **1** (ou -1 si `write` échoue).",
        "`c` est un `int` : avec `va_arg`, un `char` arrive toujours en `int`. On écrit l'octet `(unsigned char)c`."],
       [("ft_print_char('a')", "affiche a, renvoie 1"), ("ft_print_char(0)", "écrit l'octet nul, renvoie 1")],
       COMMON + r'''
void run(void)
{
	T("'a' -> \"a\", retour 1", "a", ft_print_char('a'));
	T("'Z' -> \"Z\", retour 1", "Z", ft_print_char('Z'));
	T("'0' -> \"0\", retour 1", "0", ft_print_char('0'));
	T("' ' (espace), retour 1", " ", ft_print_char(' '));
	T("'\\n', retour 1", "\n", ft_print_char('\n'));
	TL("0 (octet nul) -> 1 octet ecrit, retour 1", "", 1, ft_print_char(0));
	T("321 (= 256 + 'A') -> \"A\" (on garde l'octet de poids faible)", "A", ft_print_char(321));
}
''', allowed=ALLOWED, notes=[NOTE_OUT],
       hints=["`write(1, &ch, 1)` : `write` veut une **adresse**, d'où une variable locale `ch`.",
              "Renvoie directement le retour de `write` : il vaut 1 si tout va bien."]))

add(ex("int ft_print_str(char *s)", 1,
       "Affiche une chaîne et renvoie sa longueur (brique de `%s`).",
       ["Écrit la chaîne `s` sur la sortie standard.",
        "Renvoie le nombre de caractères écrits.",
        "Si `s` vaut `NULL`, affiche `(null)` et renvoie **6**, comme le vrai `printf(\"%s\", NULL)` sous Linux."],
       [("ft_print_str(\"salut\")", "affiche salut, renvoie 5"), ("ft_print_str(NULL)", "affiche (null), renvoie 6")],
       COMMON + r'''
void run(void)
{
	char	big[301];

	memset(big, 'x', 300);
	big[300] = '\0';
	T("\"salut\" -> retour 5", "salut", ft_print_str("salut"));
	T("\"\" -> rien, retour 0", "", ft_print_str(""));
	T("\"a\" -> retour 1", "a", ft_print_str("a"));
	T("\"42\\tParis\\n\" -> retour 9", "42\tParis\n", ft_print_str("42\tParis\n"));
	T("NULL -> \"(null)\", retour 6", "(null)", ft_print_str(NULL));
	T("300 caracteres -> retour 300", big, ft_print_str(big));
}
''', allowed=ALLOWED, notes=[NOTE_OUT],
       hints=["Compte la longueur, puis **un seul** `write(1, s, len)`.",
              "Teste `NULL` **avant** de lire `s[0]`, sinon segfault."]))

add(ex("int ft_print_nbr(int n)", 2,
       "Affiche un entier signé en base 10 et renvoie le nombre de caractères (brique de `%d` et `%i`).",
       ["Écrit `n` en décimal, avec `-` s'il est négatif.",
        "Renvoie le nombre de caractères écrits, **signe compris**.",
        "Attention à `INT_MIN` (-2147483648) : son opposé ne tient pas dans un `int`."],
       [("ft_print_nbr(-42)", "affiche -42, renvoie 3"), ("ft_print_nbr(0)", "affiche 0, renvoie 1")],
       COMMON + r'''
void run(void)
{
	T("0 -> \"0\", retour 1", "0", ft_print_nbr(0));
	T("7 -> \"7\", retour 1", "7", ft_print_nbr(7));
	T("42 -> \"42\", retour 2", "42", ft_print_nbr(42));
	T("-42 -> \"-42\", retour 3", "-42", ft_print_nbr(-42));
	T("10 -> \"10\", retour 2", "10", ft_print_nbr(10));
	T("-1 -> \"-1\", retour 2", "-1", ft_print_nbr(-1));
	T("1000 -> \"1000\", retour 4", "1000", ft_print_nbr(1000));
	T("INT_MAX -> \"2147483647\", retour 10", "2147483647", ft_print_nbr(INT_MAX));
	T("INT_MIN -> \"-2147483648\", retour 11", "-2147483648", ft_print_nbr(INT_MIN));
}
''', allowed=ALLOWED, notes=[NOTE_OUT, "Tu peux utiliser ta `ft_print_char`."],
       hints=["Comme `ft_putnbr_fd`, mais on **additionne** ce que chaque appel écrit.",
              "`count += ft_print_nbr(nb / 10);` puis `count += ft_print_char(nb % 10 + '0');`",
              "Passe par un `long long` pour `INT_MIN`."]))

add(ex("int ft_print_unsigned(unsigned int n)", 2,
       "Affiche un entier non signé en base 10 (brique de `%u`).",
       ["Écrit `n` en décimal. Pas de signe : `n` est toujours ≥ 0.",
        "Renvoie le nombre de chiffres écrits.",
        "`printf(\"%u\", -1)` affiche `4294967295` : -1 converti en `unsigned int`."],
       [("ft_print_unsigned(42)", "affiche 42, renvoie 2"), ("ft_print_unsigned(4294967295u)", "affiche 4294967295, renvoie 10")],
       COMMON + r'''
void run(void)
{
	T("0 -> \"0\", retour 1", "0", ft_print_unsigned(0));
	T("42 -> \"42\", retour 2", "42", ft_print_unsigned(42));
	T("10 -> \"10\", retour 2", "10", ft_print_unsigned(10));
	T("2147483648 (INT_MAX + 1) -> retour 10", "2147483648", ft_print_unsigned(2147483648u));
	T("UINT_MAX -> \"4294967295\", retour 10", "4294967295", ft_print_unsigned(UINT_MAX));
	T("(unsigned int)-1 -> \"4294967295\"", "4294967295", ft_print_unsigned((unsigned int)-1));
}
''', allowed=ALLOWED, notes=[NOTE_OUT],
       hints=["Même récursion que `ft_print_nbr`, sans le cas négatif."]))

add(ex("int ft_print_hex(unsigned long long n, int upper)", 2,
       "Affiche un nombre en hexadécimal (brique de `%x`, `%X` et `%p`).",
       ["Écrit `n` en base 16 : chiffres `0123456789abcdef`, ou `0123456789ABCDEF` si `upper` est non nul.",
        "Renvoie le nombre de chiffres écrits. Pas de préfixe `0x`.",
        "`unsigned long long` : assez grand pour une adresse (utile pour `%p`)."],
       [("ft_print_hex(255, 0)", "affiche ff, renvoie 2"), ("ft_print_hex(255, 1)", "affiche FF, renvoie 2")],
       COMMON + r'''
void run(void)
{
	T("0 -> \"0\", retour 1", "0", ft_print_hex(0, 0));
	T("15 -> \"f\"", "f", ft_print_hex(15, 0));
	T("16 -> \"10\"", "10", ft_print_hex(16, 0));
	T("255 -> \"ff\", retour 2", "ff", ft_print_hex(255, 0));
	T("255 majuscules -> \"FF\"", "FF", ft_print_hex(255, 1));
	T("42 majuscules -> \"2A\"", "2A", ft_print_hex(42, 1));
	T("3735928559 -> \"deadbeef\", retour 8", "deadbeef", ft_print_hex(3735928559u, 0));
	T("UINT_MAX majuscules -> \"FFFFFFFF\"", "FFFFFFFF", ft_print_hex(UINT_MAX, 1));
	T("2^64 - 1 -> \"ffffffffffffffff\", retour 16", "ffffffffffffffff", ft_print_hex(0xFFFFFFFFFFFFFFFFULL, 0));
}
''', allowed=ALLOWED, notes=[NOTE_OUT],
       hints=["Choisis la chaîne de base selon `upper`, puis `base[n % 16]`.",
              "Récursion : si `n >= 16`, écris d'abord `n / 16`."]))

add(ex("int ft_print_ptr(void *p)", 3,
       "Affiche une adresse comme `%p` : `0x` + hexadécimal minuscule.",
       ["Écrit `0x` puis l'adresse en hexadécimal minuscule.",
        "Si `p` vaut `NULL`, écrit `(nil)` (comme le `printf` de Linux, celui de la moulinette).",
        "Renvoie le nombre total de caractères écrits, `0x` compris."],
       [("ft_print_ptr((void *)255)", "affiche 0xff, renvoie 4"), ("ft_print_ptr(NULL)", "affiche (nil), renvoie 5")],
       COMMON + r'''
void run(void)
{
	int		x;
	void	*heap;

	heap = (void *)&g_out;
	T("NULL -> \"(nil)\", retour 5", "(nil)", ft_print_ptr(NULL));
	T("(void *)1 -> \"0x1\", retour 3", "0x1", ft_print_ptr((void *)1));
	T("(void *)255 -> \"0xff\", retour 4", "0xff", ft_print_ptr((void *)255));
	T("adresse d'une variable locale", ptr_hex(&x), ft_print_ptr(&x));
	T("adresse d'une variable globale", ptr_hex(heap), ft_print_ptr(heap));
	T("(void *)-1 -> 0x + 16 'f'", ptr_hex((void *)-1), ft_print_ptr((void *)-1));
}
''', allowed=ALLOWED, notes=[NOTE_OUT, "Tu peux utiliser ta `ft_print_hex` et ta `ft_print_str`."],
       hints=["Cast : `(unsigned long long)p`, puis `ft_print_hex(..., 0)`.",
              "Le retour : 2 (pour `0x`) + le nombre de chiffres.",
              "Sur Mac, `printf(\"%p\", NULL)` donne `0x0` ; la moulinette tourne sous Linux : `(nil)`."]))

add(ex("int ft_printf(const char *format, ...)", 4,
       "Le projet : recode printf avec `%c %s %p %d %i %u %x %X %%`.",
       ["Parcourt `format` : un caractère normal est écrit tel quel ; un `%` annonce une conversion.",
        "Conversions : `%c` `%s` `%p` `%d` `%i` `%u` `%x` `%X` `%%`.",
        "Lit les arguments avec `va_start`, `va_arg`, `va_end` (le bon type pour chaque conversion).",
        "Renvoie le nombre **total** de caractères écrits.",
        "Pas de buffer : on écrit directement avec `write`."],
       [("ft_printf(\"%s a %d ans\\n\", \"Ali\", 20)", "affiche Ali a 20 ans + retour à la ligne, renvoie 13"),
        ("ft_printf(\"%x %X %%\", 255, 255)", "affiche ff FF %, renvoie 7"),
        ("ft_printf(\"%p\", NULL)", "affiche (nil), renvoie 5")],
       COMMON + r'''
void run(void)
{
	int		x;
	char	e[256];

	T("\"\" -> rien, retour 0", "", ft_printf(""));
	T("texte sans conversion", "Bonjour 42 !\n", ft_printf("Bonjour 42 !\n"));
	T("%% -> \"%\"", "%", ft_printf("%%"));
	T("\"100%% %%%%\" -> \"100% %%\"", "100% %%", ft_printf("100%% %%%%"));
	T("%c : 'a'", "a", ft_printf("%c", 'a'));
	T("%c%c%c", "xyz", ft_printf("%c%c%c", 'x', 'y', 'z'));
	TL("[%c] avec 0 -> 3 octets dont un nul", "[\0]", 3, ft_printf("[%c]", 0));
	T("%s : \"chaine\"", "chaine", ft_printf("%s", "chaine"));
	T("%s vide", "<>", ft_printf("<%s>", ""));
	T("%s NULL -> \"(null)\"", "(null)", ft_printf("%s", (char *)NULL));
	T("%d : 42", "42", ft_printf("%d", 42));
	T("%i : -42", "-42", ft_printf("%i", -42));
	T("%d : 0", "0", ft_printf("%d", 0));
	T("%d : INT_MAX", "2147483647", ft_printf("%d", INT_MAX));
	T("%i : INT_MIN", "-2147483648", ft_printf("%i", INT_MIN));
	T("%u : 0 et UINT_MAX", "0 4294967295", ft_printf("%u %u", 0, UINT_MAX));
	T("%u : -1 -> 4294967295", "4294967295", ft_printf("%u", -1));
	T("%x : 255 -> ff", "ff", ft_printf("%x", 255));
	T("%X : 255 -> FF", "FF", ft_printf("%X", 255));
	T("%x : -1 -> ffffffff", "ffffffff", ft_printf("%x", -1));
	T("%X : 3735928559 -> DEADBEEF", "DEADBEEF", ft_printf("%X", 3735928559u));
	T("%x : 0", "0", ft_printf("%x", 0));
	T("%p : NULL -> (nil)", "(nil)", ft_printf("%p", NULL));
	T("%p : (void *)255 -> 0xff", "0xff", ft_printf("%p", (void *)255));
	T("%p : adresse d'une variable", ptr_hex(&x), ft_printf("%p", &x));
	T("8 arguments %d a la suite", "1 2 3 4 5 6 7 8", ft_printf("%d %d %d %d %d %d %d %d", 1, 2, 3, 4, 5, 6, 7, 8));
	T("conversions collees", "a1bff%", ft_printf("%c%d%s%x%%", 'a', 1, "b", 255));
	T("phrase", "Ali a 20 ans\n", ft_printf("%s a %d ans\n", "Ali", 20));
	snprintf(e, sizeof(e), "c=Z s=mix p=%s d=-1 i=1 u=42 x=2a X=2A %%=%%", ptr_hex((void *)16));
	T("toutes les conversions dans un format", e,
		ft_printf("c=%c s=%s p=%p d=%d i=%i u=%u x=%x X=%X %%=%%", 'Z', "mix", (void *)16, -1, 1, 42, 42, 42));
}
''', allowed=ALLOWED,
       notes=[NOTE_OUT, "Tu peux réutiliser tes fonctions `ft_print_*` des exercices précédents, ou tout écrire dans ce fichier.",
              "Si tu écris des helpers `static` dans ce fichier, donne-leur d'autres noms que `ft_print_*` (ils sont déjà déclarés dans `ft_printf.h`)."],
       hints=["`va_list ap; va_start(ap, format);` … `va_end(ap);`",
              "Une fonction `convert(char c, va_list *ap)` qui choisit la bonne brique selon `c` : passe `&ap` (un pointeur) pour que tous les appels avancent sur la même liste.",
              "Types à lire : `int` pour `c d i`, `unsigned int` pour `u x X`, `char *` pour `s`, `void *` pour `p`.",
              "Additionne le retour de chaque écriture dans un compteur, renvoie-le à la fin."]))
