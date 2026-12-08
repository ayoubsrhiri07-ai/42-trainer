#include <stdio.h>
#ifdef REF
int ft_putchar(char c) { return printf("%c", c); }
#else
int ft_putchar(char c);
#endif
int main(void)
{
	char t[] = "aZ0 \n~";
	setvbuf(stdout, NULL, _IONBF, 0);
	for (int i = 0; t[i]; i++)
		printf(" => %d\n", ft_putchar(t[i]));
	return 0;
}
