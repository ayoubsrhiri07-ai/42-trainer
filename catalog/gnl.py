"""Projet get_next_line (partie 5) : les briques (lire, couper, garder le reste) puis get_next_line.
Comme a l'ecole, les exercices qui lisent sont compiles et testes avec plusieurs BUFFER_SIZE."""
from functools import partial

from ._util import ex as _ex

ex = partial(_ex, part=5, includes='#include "get_next_line.h"\n', header="get_next_line.h", timeout=10)
EXERCISES = []
add = EXERCISES.append

SIZES = [1, 42, 10000000]
ALLOWED = ["read", "malloc", "free"]
NOTE_LIBFT = ("Le sujet interdit la libft et `lseek`, et aucune variable globale. "
              "Écris tes petites fonctions toi-même (en `static` dans ce fichier).")
NOTE_SIZES = "Testé avec `BUFFER_SIZE` = **1**, **42** et **10000000**, comme le font les testeurs de l'école."

# Briques communes des tests (chaque test est compile seul, on les recopie).
COMMON = r'''
#include <fcntl.h>
#include <unistd.h>
#include "get_next_line.h"
#ifndef O_BINARY
# define O_BINARY 0
#endif

/* ecrit s dans un fichier et le rouvre en lecture */
static int	fd_of(const char *s)
{
	int	fd;

	fd = open("gnl.txt", O_WRONLY | O_CREAT | O_TRUNC | O_BINARY, 0644);
	write(fd, s, strlen(s));
	close(fd);
	return (open("gnl.txt", O_RDONLY | O_BINARY));
}

static char	*dup_(const char *s)
{
	char	*p;

	p = malloc(strlen(s) + 1);
	strcpy(p, s);
	return (p);
}

/* compare puis libere (exp NULL : on attend NULL) */
static int	eq(char *got, const char *exp)
{
	int	ok;

	ok = (!got && !exp) || (got && exp && strcmp(got, exp) == 0);
	free(got);
	return (ok);
}
'''

add(ex("char *ft_gnl_join(char *stash, char *buf)", 2,
       "Colle `buf` au bout de la réserve `stash` et libère l'ancienne réserve.",
       ["Renvoie une **nouvelle** chaîne (avec `malloc`) : `stash` suivi de `buf`.",
        "Libère `stash` (l'ancienne réserve ne sert plus). Ne libère **pas** `buf`.",
        "`stash` peut valoir `NULL` (première lecture) : il compte comme une chaîne vide.",
        "Si `malloc` échoue : libère `stash` et renvoie `NULL`."],
       [("ft_gnl_join(NULL, \"abc\")", "\"abc\""), ("ft_gnl_join(stash, \"def\") avec stash = \"abc\"", "\"abcdef\", et stash est libérée")],
       COMMON + r'''
void run(void)
{
	static char	big[5001];
	char		buf[8];
	char		*s;

	memset(big, 'x', 5000);
	CHECK("NULL + \"abc\" -> \"abc\"", eq(ft_gnl_join(NULL, "abc"), "abc"));
	CHECK("\"abc\" + \"def\" -> \"abcdef\"", eq(ft_gnl_join(dup_("abc"), "def"), "abcdef"));
	CHECK("\"abc\" + \"\" -> \"abc\"", eq(ft_gnl_join(dup_("abc"), ""), "abc"));
	CHECK("\"\" + \"abc\" -> \"abc\"", eq(ft_gnl_join(dup_(""), "abc"), "abc"));
	CHECK("\"un\\nde\" + \"ux\\n\"", eq(ft_gnl_join(dup_("un\nde"), "ux\n"), "un\ndeux\n"));
	CHECK("NULL + 5000 caracteres", eq(ft_gnl_join(NULL, big), big));
	strcpy(buf, "salut");
	free(ft_gnl_join(NULL, buf));
	CHECK("buf n'est pas modifie", strcmp(buf, "salut") == 0);
	CHECK("l'ancienne stash est liberee", t_live() == 0);
	s = dup_("abc");
	t_fail_nth(1);
	s = ft_gnl_join(s, "def");
	t_fail_nth(0);
	CHECK("malloc echoue -> NULL", s == NULL);
	CHECK("malloc echoue -> stash liberee quand meme", t_live() == 0);
}
''', allowed=["malloc", "free"], notes=[NOTE_LIBFT],
       hints=["C'est un `ft_strjoin` qui accepte `NULL` à gauche et qui fait `free(stash)` à la fin.",
              "Une petite fonction `static` qui compte la longueur et renvoie 0 pour `NULL` évite tous les cas spéciaux.",
              "Copie `stash`, puis `buf`, puis mets le `'\\0'` **avant** de libérer."]))

add(ex("char *ft_gnl_line(char *stash)", 2,
       "Extrait la première ligne de la réserve, **avec** son `\\n`.",
       ["Renvoie une nouvelle chaîne : du début de `stash` jusqu'au premier `\\n` **compris**.",
        "S'il n'y a pas de `\\n` (dernière ligne du fichier), renvoie tout.",
        "Si `stash` vaut `NULL` ou est vide, renvoie `NULL`.",
        "Ne modifie pas et ne libère pas `stash`."],
       [("ft_gnl_line(\"abc\\ndef\")", "\"abc\\n\""), ("ft_gnl_line(\"abc\")", "\"abc\""), ("ft_gnl_line(\"\")", "NULL")],
       COMMON + r'''
void run(void)
{
	char	s[16];
	char	*l;

	CHECK("\"abc\\ndef\" -> \"abc\\n\"", eq(ft_gnl_line("abc\ndef"), "abc\n"));
	CHECK("\"abc\" (pas de \\n) -> \"abc\"", eq(ft_gnl_line("abc"), "abc"));
	CHECK("\"abc\\n\" -> \"abc\\n\"", eq(ft_gnl_line("abc\n"), "abc\n"));
	CHECK("\"\\n\" -> \"\\n\"", eq(ft_gnl_line("\n"), "\n"));
	CHECK("\"\\n\\nabc\" -> \"\\n\" (une seule ligne)", eq(ft_gnl_line("\n\nabc"), "\n"));
	CHECK("NULL -> NULL", eq(ft_gnl_line(NULL), NULL));
	CHECK("\"\" -> NULL", eq(ft_gnl_line(""), NULL));
	strcpy(s, "ab\ncd");
	free(ft_gnl_line(s));
	CHECK("stash n'est pas modifiee", strcmp(s, "ab\ncd") == 0);
	NOLEAK();
	t_fail_nth(1);
	l = ft_gnl_line(s);
	t_fail_nth(0);
	CHECK("malloc echoue -> NULL", l == NULL);
}
''', allowed=["malloc", "free"], notes=[NOTE_LIBFT],
       hints=["Compte d'abord : avance jusqu'au `\\n` ou au `'\\0'`.",
              "Si tu t'es arrêté sur un `\\n`, ajoute 1 à la longueur pour le garder.",
              "`malloc(len + 1)` : le `+ 1` est pour le `'\\0'`, pas pour le `\\n`."]))

add(ex("char *ft_gnl_rest(char *stash)", 2,
       "Garde ce qui suit la première ligne, et libère l'ancienne réserve.",
       ["Renvoie une nouvelle chaîne : tout ce qui vient **après** le premier `\\n`.",
        "S'il n'y a pas de `\\n`, ou rien après, renvoie `NULL`.",
        "Libère `stash` dans **tous** les cas. `stash` peut valoir `NULL`."],
       [("ft_gnl_rest(stash) avec \"abc\\ndef\"", "\"def\""), ("ft_gnl_rest(stash) avec \"abc\\n\"", "NULL")],
       COMMON + r'''
void run(void)
{
	char	*s;

	CHECK("\"abc\\ndef\" -> \"def\"", eq(ft_gnl_rest(dup_("abc\ndef")), "def"));
	CHECK("\"a\\nb\\nc\\n\" -> \"b\\nc\\n\"", eq(ft_gnl_rest(dup_("a\nb\nc\n")), "b\nc\n"));
	CHECK("\"\\n\\n\" -> \"\\n\"", eq(ft_gnl_rest(dup_("\n\n")), "\n"));
	CHECK("\"abc\\n\" (rien apres) -> NULL", eq(ft_gnl_rest(dup_("abc\n")), NULL));
	CHECK("\"abc\" (pas de \\n) -> NULL", eq(ft_gnl_rest(dup_("abc")), NULL));
	CHECK("\"\" -> NULL", eq(ft_gnl_rest(dup_("")), NULL));
	CHECK("NULL -> NULL", eq(ft_gnl_rest(NULL), NULL));
	CHECK("stash toujours liberee", t_live() == 0);
	s = dup_("abc\ndef");
	t_fail_nth(1);
	s = ft_gnl_rest(s);
	t_fail_nth(0);
	CHECK("malloc echoue -> NULL, stash liberee", s == NULL && t_live() == 0);
}
''', allowed=["malloc", "free"], notes=[NOTE_LIBFT, "Tu peux utiliser `ft_gnl_join` de l'exercice précédent."],
       hints=["Cherche le `\\n`, puis copie à partir de l'indice suivant.",
              "`ft_gnl_join(NULL, stash + i + 1)` fait déjà la copie.",
              "Copie **avant** de libérer : après `free(stash)`, tu n'as plus le droit de la lire."]))

add(ex("char *ft_gnl_read(int fd, char *stash)", 3,
       "Lit par paquets de `BUFFER_SIZE` jusqu'à avoir une ligne complète dans la réserve.",
       ["Lit avec `read(fd, buf, BUFFER_SIZE)` et colle chaque paquet à `stash`.",
        "S'arrête dès que `stash` contient un `\\n`, ou à la fin du fichier (`read` renvoie 0).",
        "Si `stash` contient **déjà** un `\\n` : ne lit rien.",
        "Renvoie la nouvelle réserve (`NULL` si `stash` valait `NULL` et qu'il n'y avait rien à lire).",
        "Erreur de `read` (-1) ou de `malloc` : libère tout et renvoie `NULL`."],
       [("ft_gnl_read(fd, NULL) sur \"abc\\ndef\"", "\"abc\\n\" avec BUFFER_SIZE=1, \"abc\\ndef\" avec 42"),
        ("ft_gnl_read(fd, NULL) sur un fichier vide", "NULL")],
       COMMON + r'''
/* r = debut du fichier, contient un \n, et pas plus d'un paquet en trop */
static int	good(char *r, const char *file)
{
	int		ok;
	size_t	first;

	first = strchr(file, '\n') - file + 1;
	ok = r && strlen(r) >= first && strncmp(r, file, strlen(r)) == 0
		&& strlen(r) < first + BUFFER_SIZE;
	free(r);
	return (ok);
}

void run(void)
{
	static char	big[3002];
	int			fd;
	char		*s;

	fd = fd_of("abc\ndef\nghi\n");
	t_read_reset(0);
	CHECK("lit jusqu'a avoir un \\n", good(ft_gnl_read(fd, NULL), "abc\ndef\nghi\n"));
	CHECK("read est appele avec BUFFER_SIZE", t_read_size() == BUFFER_SIZE);
	close(fd);
	fd = fd_of("abc");
	CHECK("pas de \\n : lit jusqu'a la fin", eq(ft_gnl_read(fd, NULL), "abc"));
	CHECK("fin de fichier, stash NULL -> NULL", eq(ft_gnl_read(fd, NULL), NULL));
	CHECK("fin de fichier, stash \"reste\" -> \"reste\"", eq(ft_gnl_read(fd, dup_("reste")), "reste"));
	close(fd);
	fd = fd_of("c\n");
	CHECK("stash \"ab\" + fichier \"c\\n\" -> \"abc\\n\"", eq(ft_gnl_read(fd, dup_("ab")), "abc\n"));
	close(fd);
	fd = fd_of("xyz\n");
	t_read_reset(0);
	CHECK("stash a deja un \\n : inchangee", eq(ft_gnl_read(fd, dup_("a\nb")), "a\nb"));
	CHECK("... et aucun read", t_reads() == 0);
	close(fd);
	memset(big, 'x', 3000);
	big[3000] = '\n';
	fd = fd_of(big);
	CHECK("ligne de 3000 caracteres", eq(ft_gnl_read(fd, NULL), big));
	close(fd);
	NOLEAK();
	fd = fd_of("abc\n");
	t_read_reset(1);
	s = ft_gnl_read(fd, dup_("ab"));
	t_read_reset(0);
	CHECK("erreur de read -> NULL, tout est libere", s == NULL && t_live() == 0);
	s = dup_("ab");
	t_fail_nth(1);
	s = ft_gnl_read(fd, s);
	t_fail_nth(0);
	CHECK("malloc echoue -> NULL, tout est libere", s == NULL && t_live() == 0);
	close(fd);
}
''', allowed=ALLOWED, notes=[NOTE_SIZES, NOTE_LIBFT, "Tu peux utiliser `ft_gnl_join`."], buffer_sizes=SIZES,
       hints=["Alloue `buf` avec `malloc(BUFFER_SIZE + 1)`. Un tableau `char buf[BUFFER_SIZE + 1]` plante avec 10000000 : la pile est trop petite.",
              "`read` ne met **pas** de `'\\0'` : fais `buf[n] = '\\0'` avec `n` = le retour de `read`.",
              "Boucle : `while (n > 0 && pas de \\n dans stash)`, puis `free(buf)` une seule fois à la sortie."]))

add(ex("char *get_next_line(int fd)", 4,
       "Le projet : chaque appel renvoie la ligne suivante du fichier.",
       ["Renvoie la ligne suivante lue sur `fd`, **avec** son `\\n` (sauf la dernière si le fichier ne finit pas par `\\n`).",
        "Renvoie `NULL` quand il n'y a plus rien à lire, ou en cas d'erreur.",
        "Garde ce qui a été lu en trop dans une variable `static` pour l'appel suivant.",
        "Lit avec `BUFFER_SIZE`, et le moins possible : ne lis pas tout le fichier d'un coup.",
        "Aucune fuite : une fois `NULL` renvoyé, il ne doit plus rester de mémoire allouée."],
       [("fichier \"un\\ndeux\", 1er appel", "\"un\\n\""), ("2e appel", "\"deux\""), ("3e appel", "NULL")],
       COMMON + r'''
/* lit tout le fichier ligne par ligne et compare, puis verifie NULL deux fois */
static int	file_is(const char *content, const char **exp)
{
	int	fd;
	int	ok;

	fd = fd_of(content);
	ok = 1;
	while (*exp && ok)
		ok = eq(get_next_line(fd), *exp++);
	if (ok)
		ok = eq(get_next_line(fd), NULL) && eq(get_next_line(fd), NULL);
	close(fd);
	return (ok);
}
#define F(desc, content, ...) CHECK(desc, file_is(content, (const char *[]){__VA_ARGS__ __VA_OPT__(,) NULL}))

static void	drain(int fd)
{
	char	*l;
	int		i;

	i = 0;
	while (i++ < 100 && (l = get_next_line(fd)))
		free(l);
	close(fd);
}

static int	malloc_fail(int n)
{
	int		fd;
	int		ok;
	char	*l;

	fd = fd_of("un\ndeux\n");
	t_fail_nth(n);
	l = get_next_line(fd);
	t_fail_nth(0);
	ok = (l == NULL || strcmp(l, "un\n") == 0);
	free(l);
	drain(fd);
	return (ok && t_live() == 0);
}

void run(void)
{
	static char	big[6002];
	static char	l41[64];
	static char	two[6100];
	char		*a;
	char		*b;
	int			fd;

	F("\"un\\ndeux\\ntrois\\n\"", "un\ndeux\ntrois\n", "un\n", "deux\n", "trois\n");
	F("derniere ligne sans \\n", "un\ndeux", "un\n", "deux");
	F("une seule ligne sans \\n", "salut", "salut");
	F("fichier vide -> NULL", "");
	F("\"\\n\" seul", "\n", "\n");
	F("lignes vides \"\\n\\n\\nfin\"", "\n\n\nfin", "\n", "\n", "\n", "fin");
	memset(l41, 'a', 41);
	l41[41] = '\n';
	sprintf(two, "%sb\n", l41);
	F("ligne de 42 caracteres pile (\\n compris)", two, l41, "b\n");
	memset(big, 'x', 6000);
	big[6000] = '\n';
	sprintf(two, "%sfin", big);
	F("ligne de 6000 caracteres puis \"fin\"", two, big, "fin");
	CHECK("fd = -1 -> NULL", eq(get_next_line(-1), NULL));
	fd = fd_of("abc\n");
	close(fd);
	CHECK("fd ferme -> NULL", eq(get_next_line(fd), NULL));
	fd = fd_of("un\ndeux\n");
	a = get_next_line(fd);
	b = get_next_line(fd);
	CHECK("la 1re ligne reste intacte apres le 2e appel", a && b && !strcmp(a, "un\n") && !strcmp(b, "deux\n"));
	free(a);
	free(b);
	drain(fd);
	fd = fd_of("abc\ndef\nghi\njkl\nmno\npqr\nstu\nvwx\nyz\nabc\ndef\nghi\njkl\n");
	t_read_reset(0);
	free(get_next_line(fd));
	CHECK("read est appele avec BUFFER_SIZE", t_read_size() == BUFFER_SIZE);
	CHECK("1re ligne : ne lit pas tout le fichier", t_reads() <= 4 / BUFFER_SIZE + 2);
	drain(fd);
	fd = fd_of("abcdef");
	t_read_reset(2);
	CHECK("erreur au 2e read -> NULL", eq(get_next_line(fd), NULL));
	t_read_reset(0);
	close(fd);
	F("... et le fichier suivant est lu proprement", "ok\n", "ok\n");
	NOLEAK();
	CHECK("malloc qui echoue : ni crash ni fuite", malloc_fail(1) && malloc_fail(2) && malloc_fail(3) && malloc_fail(4));
}
''', allowed=ALLOWED, buffer_sizes=SIZES,
       notes=[NOTE_SIZES, NOTE_LIBFT,
              "Tu peux réutiliser tes briques `ft_gnl_*`, ou tout écrire dans ce fichier (avec d'autres noms si tes fonctions sont `static`).",
              "Pour le vrai rendu : `get_next_line.c`, `get_next_line_utils.c` et `get_next_line.h`. La norme limite à 5 fonctions par fichier."],
       hints=["Trois étapes : lire jusqu'à un `\\n`, extraire la ligne, garder le reste.",
              "`static char *stash;` garde sa valeur entre deux appels et vaut `NULL` au départ.",
              "Plus de ligne à renvoyer : `free(stash)`, `stash = NULL`, puis `return (NULL)`.",
              "Avec les briques : `ft_gnl_read`, puis `ft_gnl_line`, puis `ft_gnl_rest`."]))
