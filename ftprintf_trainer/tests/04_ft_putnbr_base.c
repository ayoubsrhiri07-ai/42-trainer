#include <stdio.h>
#include <string.h>
#include <limits.h>
#ifdef REF
int ft_putnbr_base(unsigned long n, char *base)
{
	if (!strcmp(base, "0123456789")) return printf("%lu", n);
	if (!strcmp(base, "0123456789abcdef")) return printf("%lx", n);
	if (!strcmp(base, "0123456789ABCDEF")) return printf("%lX", n);
	return printf("%lo", n);
}
#else
int ft_putnbr_base(unsigned long n, char *base);
#endif
int main(void)
{
	unsigned long t[] = {0, 1, 7, 8, 15, 16, 255, 4096, 3735928559UL, ULONG_MAX};
	char *b[] = {"0123456789", "0123456789abcdef", "0123456789ABCDEF", "01234567"};
	setvbuf(stdout, NULL, _IONBF, 0);
	for (int j = 0; j < 4; j++)
		for (int i = 0; i < 10; i++)
			printf(" => %d\n", ft_putnbr_base(t[i], b[j]));
	return 0;
}
