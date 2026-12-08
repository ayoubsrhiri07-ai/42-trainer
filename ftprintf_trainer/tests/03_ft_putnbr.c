#include <stdio.h>
#include <limits.h>
#ifdef REF
int ft_putnbr(int n) { return printf("%d", n); }
#else
int ft_putnbr(int n);
#endif
int main(void)
{
	int t[] = {0, 1, -1, 9, 10, 42, -42, 12345, INT_MAX, INT_MIN};
	setvbuf(stdout, NULL, _IONBF, 0);
	for (int i = 0; i < 10; i++)
		printf(" => %d\n", ft_putnbr(t[i]));
	return 0;
}
