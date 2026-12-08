#include <stdio.h>
#ifdef REF
int ft_putstr(char *s) { return printf("%s", s ? s : "(null)"); }
#else
int ft_putstr(char *s);
#endif
int main(void)
{
	char *t[] = {"salut", "", "42 Paris\t!", "a", NULL};
	setvbuf(stdout, NULL, _IONBF, 0);
	for (int i = 0; i < 5; i++)
		printf(" => %d\n", ft_putstr(t[i]));
	return 0;
}
