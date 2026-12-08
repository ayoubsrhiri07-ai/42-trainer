#include <stdio.h>
#include <limits.h>
#ifdef REF
# define ft_printf printf
#else
int ft_printf(const char *, ...);
#endif
#define T(...) printf(" => %d\n", ft_printf(__VA_ARGS__))
int main(void)
{
	int x;
	setvbuf(stdout, NULL, _IONBF, 0);
	T("");
	T("texte simple");
	T("%%");
	T("100%% %%%%");
	T("%c%c%c", 'a', '0', ' ');
	T("[%c]", 0);
	T("%s", "chaine");
	T("%s|%s", "", (char *)NULL);
	T("%d %i %d %i", 0, -42, INT_MAX, INT_MIN);
	T("%u %u %u", 0, UINT_MAX, -1);
	T("%x %X %x %X", 0, 255, 3735928559u, -1);
	T("%p %p", (void *)NULL, (void *)255);
	T("%p", (void *)&x);
	T("%p", (void *)-1L);
	T("%c|%s|%p|%d|%i|%u|%x|%X|%%", 'Z', "mix", (void *)16, -1, 1, 42, 42, 42);
	return 0;
}
