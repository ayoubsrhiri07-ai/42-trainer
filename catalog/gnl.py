"""Projet get_next_line (partie 5, sujet v14.3) : les briques de get_next_line_utils.c,
puis get_next_line elle-meme (et le bonus multi-fd).

get_next_line est compilee et testee **plusieurs fois** : sans -D BUFFER_SIZE, puis avec
BUFFER_SIZE = 1, 42, 9999 et 10000000 (voir `variants` dans engine.grade)."""
from functools import partial

from ._util import ex as _ex

ex = partial(_ex, part=5, includes='#include "get_next_line.h"\n', no_libft=True)
EXERCISES = []
add = EXERCISES.append

UTILS_NOTE = ("Dans le vrai projet, les helpers vont dans `get_next_line_utils.c` et tu leur donnes les noms "
              "que tu veux. Ici, ils ont des noms fixes (`gnl_*`) pour pouvoir être testés un par un.")

# --------------------------------------------------------------------------- briques
add(ex("char *gnl_strchr(const char *s, int c)", 1,
       "Cherche un caractère dans une chaîne qui peut être `NULL` (pour savoir si la réserve contient déjà un `\\n`).",
       ["Renvoie un pointeur sur la **première** occurrence de `c` dans `s`, ou `NULL` si `c` n'y est pas.",
        "Comme `strchr` : chercher `'\\0'` renvoie un pointeur sur le `'\\0'` final.",
        "**Différence** avec `ft_strchr` : si `s` vaut `NULL`, renvoie `NULL` (au début, la réserve est vide)."],
       [("gnl_strchr(\"abc\\ndef\", '\\n')", "pointeur sur le \\n (s + 3)"), ("gnl_strchr(\"abc\", '\\n')", "NULL"),
        ("gnl_strchr(NULL, '\\n')", "NULL")],
       r'''
#include "get_next_line.h"

void run(void)
{
	const char	*s = "abc\ndef\n";

	CHECK("\"abc\\ndef\\n\", '\\n' -> s + 3 (le premier)", gnl_strchr(s, '\n') == s + 3);
	CHECK("\"abc\\ndef\\n\", 'a' -> s", gnl_strchr(s, 'a') == s);
	CHECK("\"abc\\ndef\\n\", 'f' -> s + 6", gnl_strchr(s, 'f') == s + 6);
	CHECK("\"abc\", '\\n' -> NULL", gnl_strchr("abc", '\n') == NULL);
	CHECK("\"\", '\\n' -> NULL", gnl_strchr("", '\n') == NULL);
	CHECK("NULL, '\\n' -> NULL (pas de crash)", gnl_strchr(NULL, '\n') == NULL);
	CHECK("NULL, '\\0' -> NULL", gnl_strchr(NULL, '\0') == NULL);
	CHECK("\"abc\", '\\0' -> pointeur sur le '\\0' final", gnl_strchr(s, '\0') == s + 8);
	CHECK("\"\\n\" seul -> s", gnl_strchr("\n", '\n') != NULL);
	CHECK("c = 'a' + 256 -> trouve 'a' (comparaison en char)", gnl_strchr(s, 'a' + 256) == s);
}
''', allowed=["malloc", "free"], notes=[UTILS_NOTE],
       hints=["Commence par `if (!s) return (NULL);`.",
              "Puis la boucle de `ft_strchr` : `while (*s) { if (*s == (char)c) return ((char *)s); s++; }`.",
              "Après la boucle, `s` pointe sur le `'\\0'` : renvoie-le si `c` vaut `'\\0'`."]))

add(ex("char *gnl_strjoin(char *stash, const char *buf)", 2,
       "Colle `buf` au bout de la réserve `stash` dans une nouvelle chaîne, et libère l'ancienne réserve.",
       ["Renvoie une nouvelle chaîne (malloc) qui contient `stash` puis `buf`.",
        "`stash` peut valoir `NULL` (premier appel) : il compte alors comme une chaîne vide.",
        "**Libère `stash`** dans tous les cas (y compris si le `malloc` échoue) : c'est ce qui évite les fuites quand on fait `stash = gnl_strjoin(stash, buf);`.",
        "Si le `malloc` échoue : renvoie `NULL`."],
       [("gnl_strjoin(NULL, \"abc\")", "\"abc\" (nouvelle chaîne)"), ("gnl_strjoin(\"ab\" (alloué), \"cd\")", "\"abcd\", et l'ancien \"ab\" est libéré")],
       r'''
#include "get_next_line.h"

static char	*dup_s(const char *s)
{
	char	*d;

	t_nofail(1);
	d = malloc(strlen(s) + 1);
	t_nofail(0);
	strcpy(d, s);
	return (d);
}

void run(void)
{
	char	*r;
	char	big[5001];

	r = gnl_strjoin(NULL, "abc");
	CHECK("NULL + \"abc\" -> \"abc\"", r && strcmp(r, "abc") == 0);
	free(r);
	r = gnl_strjoin(dup_s("ab"), "cd");
	CHECK("\"ab\" + \"cd\" -> \"abcd\"", r && strcmp(r, "abcd") == 0);
	free(r);
	r = gnl_strjoin(dup_s("ligne"), "");
	CHECK("\"ligne\" + \"\" -> \"ligne\"", r && strcmp(r, "ligne") == 0);
	free(r);
	r = gnl_strjoin(dup_s(""), "x\ny");
	CHECK("\"\" + \"x\\ny\" -> \"x\\ny\"", r && strcmp(r, "x\ny") == 0);
	free(r);
	r = gnl_strjoin(NULL, "");
	CHECK("NULL + \"\" -> \"\" (chaine vide allouee)", r && r[0] == '\0');
	free(r);
	memset(big, 'z', 5000);
	big[5000] = '\0';
	r = gnl_strjoin(dup_s("debut:"), big);
	CHECK("\"debut:\" + 5000 'z' -> 5006 caracteres", r && strlen(r) == 5006 && strncmp(r, "debut:zz", 8) == 0 && r[5005] == 'z');
	free(r);
	NOLEAK();
	t_fail_nth(1);
	r = gnl_strjoin(dup_s("abc"), "def");
	t_fail_nth(0);
	CHECK("malloc qui echoue -> NULL", r == NULL);
	CHECK("malloc qui echoue -> l'ancienne reserve est quand meme liberee", t_live() == 0);
	NOLEAK();
}
''', allowed=["malloc", "free"], notes=[UTILS_NOTE],
       hints=["Calcule les deux longueurs (attention : `stash` peut être `NULL`).",
              "`malloc(a + b + 1)`, recopie `stash` puis `buf`, termine par `'\\0'`.",
              "N'oublie pas `free(stash)`, **même si** le `malloc` a échoué."]))

add(ex("char *gnl_get_line(const char *stash)", 2,
       "Extrait la première ligne de la réserve : du début jusqu'au `\\n` inclus (ou jusqu'à la fin s'il n'y a pas de `\\n`).",
       ["Renvoie une nouvelle chaîne (malloc) avec la première ligne de `stash`, `\\n` compris.",
        "S'il n'y a pas de `\\n`, renvoie une copie de toute la réserve (c'est la dernière ligne d'un fichier qui ne finit pas par `\\n`).",
        "Si `stash` vaut `NULL` ou `\"\"` : renvoie `NULL` (il n'y a plus rien à lire).",
        "Ne modifie pas `stash`."],
       [("gnl_get_line(\"abc\\ndef\")", "\"abc\\n\""), ("gnl_get_line(\"fin\")", "\"fin\""), ("gnl_get_line(\"\")", "NULL")],
       r'''
#include "get_next_line.h"

#define L(desc, in, exp) do { char *r_ = gnl_get_line(in); \
	CHECK(desc, r_ && strcmp(r_, exp) == 0); free(r_); } while (0)

void run(void)
{
	char	*r;
	char	big[3002];

	L("\"abc\\ndef\" -> \"abc\\n\" (le \\n est garde)", "abc\ndef", "abc\n");
	L("\"abc\\n\" -> \"abc\\n\"", "abc\n", "abc\n");
	L("\"\\n\" -> \"\\n\" (ligne vide)", "\n", "\n");
	L("\"\\n\\nx\" -> \"\\n\"", "\n\nx", "\n");
	L("\"fin\" (pas de \\n) -> \"fin\"", "fin", "fin");
	L("\"a\" -> \"a\"", "a", "a");
	r = gnl_get_line("");
	CHECK("\"\" -> NULL", r == NULL);
	free(r);
	r = gnl_get_line(NULL);
	CHECK("NULL -> NULL", r == NULL);
	free(r);
	memset(big, 'q', 3000);
	big[3000] = '\n';
	big[3001] = '\0';
	r = gnl_get_line(big);
	CHECK("3000 'q' + \\n -> 3001 caracteres", r && strlen(r) == 3001 && r[3000] == '\n');
	free(r);
	NOLEAK();
	t_fail_nth(1);
	r = gnl_get_line("abc\n");
	t_fail_nth(0);
	CHECK("malloc qui echoue -> NULL", r == NULL);
	NOLEAK();
}
''', allowed=["malloc", "free"], notes=[UTILS_NOTE],
       hints=["Compte les caractères jusqu'au `\\n` ou au `'\\0'`, puis **+1** si tu t'es arrêté sur un `\\n`.",
              "`malloc(len + 1)`, recopie `len` caractères, ajoute le `'\\0'`.",
              "Teste `!stash || !stash[0]` en premier."]))

add(ex("char *gnl_next_stash(char *stash)", 3,
       "Garde ce qui reste après la première ligne (pour le prochain appel) et libère l'ancienne réserve.",
       ["Renvoie une nouvelle chaîne (malloc) avec tout ce qui suit le premier `\\n` de `stash`.",
        "S'il n'y a pas de `\\n`, ou rien après lui : renvoie `NULL` (la réserve est vide).",
        "**Libère toujours `stash`** (on écrit `stash = gnl_next_stash(stash);`).",
        "Si le `malloc` échoue : renvoie `NULL` (et `stash` est libéré)."],
       [("gnl_next_stash(\"abc\\ndef\")", "\"def\""), ("gnl_next_stash(\"abc\\n\")", "NULL"), ("gnl_next_stash(\"abc\")", "NULL")],
       r'''
#include "get_next_line.h"

static char	*dup_s(const char *s)
{
	char	*d;

	t_nofail(1);
	d = malloc(strlen(s) + 1);
	t_nofail(0);
	strcpy(d, s);
	return (d);
}

#define N(desc, in, exp) do { char *r_ = gnl_next_stash(dup_s(in)); \
	CHECK(desc, r_ && strcmp(r_, exp) == 0); free(r_); } while (0)
#define Z(desc, in) do { char *r_ = gnl_next_stash(dup_s(in)); \
	CHECK(desc, r_ == NULL); free(r_); } while (0)

void run(void)
{
	char	*r;

	N("\"abc\\ndef\" -> \"def\"", "abc\ndef", "def");
	N("\"abc\\ndef\\nghi\\n\" -> \"def\\nghi\\n\"", "abc\ndef\nghi\n", "def\nghi\n");
	N("\"\\nx\" -> \"x\"", "\nx", "x");
	N("\"\\n\\n\" -> \"\\n\"", "\n\n", "\n");
	Z("\"abc\\n\" -> NULL (rien apres le \\n)", "abc\n");
	Z("\"abc\" -> NULL (pas de \\n : tout a ete rendu)", "abc");
	Z("\"\\n\" -> NULL", "\n");
	Z("\"\" -> NULL", "");
	r = gnl_next_stash(NULL);
	CHECK("NULL -> NULL (pas de crash)", r == NULL);
	CHECK("l'ancienne reserve est toujours liberee", t_live() == 0);
	t_fail_nth(1);
	r = gnl_next_stash(dup_s("abc\ndef"));
	t_fail_nth(0);
	CHECK("malloc qui echoue -> NULL", r == NULL);
	CHECK("malloc qui echoue -> l'ancienne reserve est liberee", t_live() == 0);
	NOLEAK();
}
''', allowed=["malloc", "free"], notes=[UTILS_NOTE],
       hints=["Trouve l'indice du premier `\\n`. S'il n'existe pas ou si `stash[i + 1] == '\\0'` : `free(stash)` et `return (NULL)`.",
              "Sinon copie ce qui commence à `i + 1` dans une nouvelle chaîne.",
              "Termine **toujours** par `free(stash)` avant de renvoyer."]))

# --------------------------------------------------------------------------- get_next_line
COMMON = r'''
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#ifdef _WIN32
# include <io.h>
# include <wchar.h>
# include <stdint.h>
#endif
#ifndef O_BINARY
# define O_BINARY 0
#endif
#include HEADER

static int	g_file = 0;

#ifdef _WIN32
static void	no_crash(const wchar_t *e, const wchar_t *f, const wchar_t *fi, unsigned int l, uintptr_t r)
{
	(void)e; (void)f; (void)fi; (void)l; (void)r;
}
#endif

static void	setup(void)
{
#ifdef _WIN32
	/* read() sur un fd invalide doit renvoyer -1, pas fermer le programme */
	_set_invalid_parameter_handler(no_crash);
#endif
}

/* cree un fichier avec ce contenu et l'ouvre en lecture */
static int	file_with(const char *content, size_t len)
{
	char	name[64];
	FILE	*f;

	snprintf(name, sizeof(name), "gnl_test_%d.txt", g_file++);
	f = fopen(name, "wb");
	if (len)
		fwrite(content, 1, len, f);
	fclose(f);
	return (open(name, O_RDONLY | O_BINARY));
}

static int	pipe_open(int fds[2])
{
#ifdef _WIN32
	return (_pipe(fds, 1 << 20, _O_BINARY));
#else
	return (pipe(fds));
#endif
}

/* un tube deja rempli et ferme cote ecriture : read finit par renvoyer 0 */
static int	pipe_with(const char *content)
{
	int	fds[2];

	if (pipe_open(fds) != 0)
		return (-1);
	write(fds[1], content, strlen(content));
	close(fds[1]);
	return (fds[0]);
}

/* lit toutes les lignes de fd et les compare a exp (tableau termine par NULL) ;
** ensuite get_next_line doit encore renvoyer NULL */
static int	lines_are(int fd, const char **exp)
{
	char	*l;
	int		i;
	int		ok;

	i = 0;
	ok = 1;
	while (exp[i])
	{
		l = get_next_line(fd);
		if (!l)
			return (0);
		if (strcmp(l, exp[i]) != 0)
			ok = 0;
		free(l);
		i++;
	}
	l = get_next_line(fd);
	if (l)
	{
		ok = 0;
		while (l)
		{
			free(l);
			l = get_next_line(fd);
		}
	}
	l = get_next_line(fd);
	if (l)
	{
		free(l);
		return (0);
	}
	return (ok);
}

/* lit fd jusqu'au bout sans rien verifier (pour vider la reserve) */
static void	drain(int fd)
{
	char	*l;
	int		guard;

	guard = 0;
	l = get_next_line(fd);
	while (l && guard++ < 100000)
	{
		free(l);
		l = get_next_line(fd);
	}
}

#define FILE_LINES(desc, content, ...) do { const char *e_[] = {__VA_ARGS__, NULL}; \
	int fd_ = file_with(content, strlen(content)); check_begin(desc); \
	check_end(lines_are(fd_, e_), __LINE__); close(fd_); } while (0)

static char	*repeat(char c, int n, int nl)
{
	static char	b[4][20002];
	static int	k = 0;
	char		*p;

	p = b[k++ % 4];
	memset(p, c, n);
	if (nl)
		p[n++] = '\n';
	p[n] = '\0';
	return (p);
}
'''

MANDATORY_TESTS = r'''
void run(void)
{
	int		fd;
	int		fds[2];
	int		saved;
	char	*l;
	char	*big;
	char	**exp;
	int		i;
	int		len;

	setup();
	fd = file_with("", 0);
	l = get_next_line(fd);
	CHECK("fichier vide -> NULL", l == NULL);
	free(l);
	close(fd);
	FILE_LINES("\"a\" (pas de \\n final) -> \"a\"", "a", "a");
	FILE_LINES("\"\\n\" -> \"\\n\"", "\n", "\n");
	FILE_LINES("\"\\n\\n\\n\" -> 3 lignes vides", "\n\n\n", "\n", "\n", "\n");
	FILE_LINES("\"abc\\n\" -> \"abc\\n\" puis NULL", "abc\n", "abc\n");
	FILE_LINES("\"abc\\ndef\" -> \"abc\\n\", \"def\"", "abc\ndef", "abc\n", "def");
	FILE_LINES("\"abc\\ndef\\n\" -> \"abc\\n\", \"def\\n\"", "abc\ndef\n", "abc\n", "def\n");
	FILE_LINES("lignes vides au milieu", "un\n\n\ndeux\n", "un\n", "\n", "\n", "deux\n");
	FILE_LINES("ligne de 41 caracteres + \\n", repeat('a', 41, 1), repeat('a', 41, 1));
	FILE_LINES("ligne de 42 caracteres + \\n", repeat('b', 42, 1), repeat('b', 42, 1));
	FILE_LINES("ligne de 43 caracteres + \\n", repeat('c', 43, 1), repeat('c', 43, 1));
	FILE_LINES("ligne de 42 caracteres sans \\n", repeat('d', 42, 0), repeat('d', 42, 0));
	FILE_LINES("ligne de 10000 caracteres + \\n", repeat('e', 10000, 1), repeat('e', 10000, 1));
	FILE_LINES("ligne de 10000 caracteres sans \\n", repeat('f', 10000, 0), repeat('f', 10000, 0));

	/* 300 lignes de longueurs variees */
	t_nofail(1);
	big = malloc(300 * 120);
	exp = malloc(301 * sizeof(char *));
	len = 0;
	i = 0;
	while (i < 300)
	{
		int	n = (i * 37) % 110;

		exp[i] = big + len;
		memset(big + len, 'A' + i % 26, n);
		big[len + n] = '\n';
		big[len + n + 1] = '\0';
		len += n + 2;
		i++;
	}
	exp[300] = NULL;
	{
		char	*flat = malloc(len + 1);
		int		k = 0;

		i = 0;
		while (i < 300)
		{
			strcpy(flat + k, exp[i]);
			k += strlen(exp[i]);
			i++;
		}
		t_nofail(0);
		fd = file_with(flat, k);
		check_begin("300 lignes de longueurs differentes (0 a 109)");
		check_end(lines_are(fd, (const char **)exp), __LINE__);
		close(fd);
		t_nofail(1);
		free(flat);
	}
	free(big);
	free(exp);
	t_nofail(0);
	NOLEAK();

	/* un fd n'est pas toujours un fichier */
	fd = pipe_with("tube 1\ntube 2\nfin");
	check_begin("tube (pipe) : \"tube 1\\n\", \"tube 2\\n\", \"fin\"");
	{
		const char	*e[] = {"tube 1\n", "tube 2\n", "fin", NULL};
		check_end(lines_are(fd, e), __LINE__);
	}
	close(fd);
	saved = dup(0);
	fd = pipe_with("entree 1\nentree 2\n");
	dup2(fd, 0);
	close(fd);
	check_begin("entree standard (fd 0)");
	{
		const char	*e[] = {"entree 1\n", "entree 2\n", NULL};
		check_end(lines_are(0, e), __LINE__);
	}
	dup2(saved, 0);
	close(saved);

	/* erreurs */
	l = get_next_line(-1);
	CHECK("fd -1 -> NULL", l == NULL);
	free(l);
	l = get_next_line(1000);
	CHECK("fd 1000 (jamais ouvert) -> NULL", l == NULL);
	free(l);
	fd = file_with("ferme\n", 6);
	close(fd);
	l = get_next_line(fd);
	CHECK("fd deja ferme -> NULL", l == NULL);
	free(l);
	NOLEAK();

	/* malloc qui echoue */
	i = 1;
	while (i <= 3)
	{
		char	desc[80];

		fd = file_with("ligne 1\nligne 2\n", 16);
		t_fail_nth(i);
		l = get_next_line(fd);
		t_fail_nth(0);
		snprintf(desc, sizeof(desc), "%de malloc qui echoue -> NULL ou \"ligne 1\\n\", pas de crash", i);
		CHECK(desc, l == NULL || strcmp(l, "ligne 1\n") == 0);
		free(l);
		drain(fd);
		close(fd);
		i++;
	}
	CHECK("apres les malloc rates puis lecture jusqu'au bout : aucune fuite", t_live() == 0);

	/* lire le moins possible : le tube reste ouvert, un read de trop bloquerait */
	if (pipe_open(fds) == 0)
	{
		write(fds[1], "deja la\nsuite", 13);
		l = get_next_line(fds[0]);
		CHECK("ne lit pas tout d'avance : rend \"deja la\\n\" sans attendre la fin du tube", l && strcmp(l, "deja la\n") == 0);
		free(l);
		write(fds[1], " et fin\n", 8);
		close(fds[1]);
		l = get_next_line(fds[0]);
		CHECK("puis \"suite et fin\\n\" (le reste garde entre deux appels)", l && strcmp(l, "suite et fin\n") == 0);
		free(l);
		l = get_next_line(fds[0]);
		CHECK("puis NULL", l == NULL);
		free(l);
		close(fds[0]);
	}
	NOLEAK();
}
'''

VARIANTS = [("sans -D BUFFER_SIZE", []), ("BUFFER_SIZE=1", ["-D", "BUFFER_SIZE=1"]),
            ("BUFFER_SIZE=42", ["-D", "BUFFER_SIZE=42"]), ("BUFFER_SIZE=9999", ["-D", "BUFFER_SIZE=9999"]),
            ("BUFFER_SIZE=10000000", ["-D", "BUFFER_SIZE=10000000"])]

GNL_DETAILS = [
    "Chaque appel renvoie la **ligne suivante** du fd, `\\n` compris (sauf la dernière ligne si le fichier ne finit pas par `\\n`).",
    "Renvoie `NULL` quand il n'y a plus rien à lire, ou en cas d'erreur (fd invalide, `read` qui échoue, `malloc` qui échoue).",
    "Doit marcher sur un fichier **et** sur l'entrée standard (et sur un tube).",
    "`BUFFER_SIZE` est fixé à la compilation (`-D BUFFER_SIZE=n`) : la fonction doit marcher avec 1 comme avec 10000000, et aussi **sans** `-D` (valeur par défaut dans le `.h`).",
    "Lis **le moins possible** : dès que tu as un `\\n`, rends la ligne. Ne lis pas tout le fichier d'avance.",
    "Interdit : ta libft, `lseek`, les **variables globales**. Autorisé : `read`, `malloc`, `free`.",
]
GNL_NOTES = [
    "Le test compile ton fichier **5 fois** : sans `-D BUFFER_SIZE`, puis avec `BUFFER_SIZE` = 1, 42, 9999 et 10000000. Chaque ligne de résultat dit pour quelle valeur.",
    "Tu peux appeler les briques `gnl_strchr`, `gnl_strjoin`, `gnl_get_line` et `gnl_next_stash` (déclarées dans `get_next_line.h`), ou écrire tes propres helpers `static` dans ce fichier.",
    "Dans le vrai projet tu rends 3 fichiers à la racine du dépôt : `get_next_line.c`, `get_next_line_utils.c` (tes helpers) et `get_next_line.h` (le prototype, et un `BUFFER_SIZE` par défaut dans un `#ifndef`).",
    "Avec `BUFFER_SIZE=10000000`, un tableau `char buf[BUFFER_SIZE + 1]` sur la pile fait 10 Mo : ça plante (la pile fait 1 à 8 Mo). Utilise `malloc`.",
]

add(ex("char *get_next_line(int fd)", 4,
       "Le projet : renvoie la ligne suivante lue sur un file descriptor, un appel après l'autre.",
       GNL_DETAILS,
       [("get_next_line(fd)  // fichier \"ab\\ncd\"", "1er appel : \"ab\\n\""), ("get_next_line(fd)", "2e appel : \"cd\""),
        ("get_next_line(fd)", "3e appel : NULL")],
       '#define HEADER "get_next_line.h"\n' + COMMON + MANDATORY_TESTS,
       allowed=["read", "malloc", "free"], notes=GNL_NOTES, variants=VARIANTS, no_globals=True, timeout=15,
       hints=["Une variable `static char *stash;` garde ce qui a été lu **en trop** entre deux appels.",
              "Boucle : tant que `stash` ne contient pas de `\\n`, `read` un bloc de `BUFFER_SIZE` octets et colle-le à `stash`. Arrête-toi si `read` renvoie 0 (fin) ou -1 (erreur).",
              "Ensuite : `line = gnl_get_line(stash);` puis `stash = gnl_next_stash(stash);` et renvoie `line`.",
              "Le buffer de lecture : `malloc(BUFFER_SIZE + 1)` (pas un tableau sur la pile), à libérer avant de sortir.",
              "Si `read` renvoie -1 : libère `stash`, remets-le à `NULL`, renvoie `NULL`."]))

BONUS_TESTS = r'''
void run(void)
{
	int		a;
	int		b;
	int		c;
	char	*l;
	int		ok;

	setup();
	FILE_LINES("un seul fichier : \"abc\\ndef\"", "abc\ndef", "abc\n", "def");
	a = file_with("a1\na2\na3\n", 9);
	b = file_with("b1\nb2\n", 6);
	c = pipe_with("c1\nc2\nc3\nc4");
	ok = 1;
	l = get_next_line(a); ok &= l && !strcmp(l, "a1\n"); free(l);
	l = get_next_line(b); ok &= l && !strcmp(l, "b1\n"); free(l);
	l = get_next_line(c); ok &= l && !strcmp(l, "c1\n"); free(l);
	CHECK("3 fd a tour de role : a1, b1, c1", ok);
	ok = 1;
	l = get_next_line(a); ok &= l && !strcmp(l, "a2\n"); free(l);
	l = get_next_line(b); ok &= l && !strcmp(l, "b2\n"); free(l);
	l = get_next_line(c); ok &= l && !strcmp(l, "c2\n"); free(l);
	CHECK("puis a2, b2, c2 (chaque fd garde sa reserve)", ok);
	l = get_next_line(b);
	CHECK("b est fini -> NULL", l == NULL);
	free(l);
	ok = 1;
	l = get_next_line(c); ok &= l && !strcmp(l, "c3\n"); free(l);
	l = get_next_line(a); ok &= l && !strcmp(l, "a3\n"); free(l);
	l = get_next_line(c); ok &= l && !strcmp(l, "c4"); free(l);
	CHECK("puis c3, a3, c4 (dans le desordre)", ok);
	l = get_next_line(a);
	ok = (l == NULL);
	free(l);
	l = get_next_line(c);
	ok &= (l == NULL);
	free(l);
	CHECK("a et c finis -> NULL", ok);
	close(a);
	close(b);
	close(c);
	NOLEAK();
	l = get_next_line(-1);
	CHECK("fd -1 -> NULL", l == NULL);
	free(l);
	a = file_with(repeat('x', 5000, 1), 5001);
	b = file_with("court\n", 6);
	l = get_next_line(b);
	ok = l && !strcmp(l, "court\n");
	free(l);
	l = get_next_line(a);
	ok &= l && strlen(l) == 5001;
	free(l);
	drain(a);
	drain(b);
	close(a);
	close(b);
	CHECK("longue ligne sur un fd, courte sur l'autre", ok);
	NOLEAK();
}
'''

add(ex("char *get_next_line(int fd)", 4,
       "Bonus : la même fonction, avec une seule variable statique, qui gère plusieurs fd en même temps.",
       ["Même comportement que `get_next_line`.",
        "Peut lire le fd 3, puis le 4, puis le 5, puis de nouveau le 3… **sans mélanger** ce qui a été lu sur chacun.",
        "Une seule variable `static` (par exemple un tableau de réserves, une par fd).",
        "Fichiers rendus : `get_next_line_bonus.c`, `get_next_line_utils_bonus.c`, `get_next_line_bonus.h`."],
       [("get_next_line(3); get_next_line(4); get_next_line(3);", "ligne 1 de fd 3, ligne 1 de fd 4, ligne 2 de fd 3")],
       '#define HEADER "get_next_line_bonus.h"\n' + COMMON + BONUS_TESTS,
       allowed=["read", "malloc", "free"], variants=VARIANTS, no_globals=True, timeout=15,
       id="get_next_line_bonus", title="get_next_line (bonus)", includes='#include "get_next_line_bonus.h"\n',
       notes=["Le bonus n'est noté que si la partie obligatoire est **parfaite**.",
              "`get_next_line_bonus.h` définit `FD_MAX` (1024) : la taille de ton tableau de réserves. Refuse les fd hors de `[0, FD_MAX[`."] + GNL_NOTES[:2],
       hints=["`static char *stash[FD_MAX];` : une case par fd, toutes à `NULL` au départ.",
              "Vérifie `fd < 0 || fd >= FD_MAX` avant d'utiliser `stash[fd]`.",
              "Le reste est identique à la partie obligatoire, avec `stash[fd]` à la place de `stash`."]))
