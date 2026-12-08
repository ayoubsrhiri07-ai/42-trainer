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
	setvbuf(stdout, NULL, _IONBF, 0);
	T("");
	T("hello");
	T("%s", "toto");
	T("Magic %s is %d", "number", 42);
	T("Hexa %x", 42);
	T("%d %d %d", 0, -1, INT_MIN);
	T("%d", INT_MAX);
	T("%x %x %x", 0, 255, -1);
	T("%s|%s|%s", "", "a", (char *)NULL);
	T("%s%d%x%s", "x", 1, 16, "y");
	return 0;
}
