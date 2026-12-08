#include <stdio.h>
#ifdef REF
int ft_putptr(void *p) { return printf("%p", p); }
#else
int ft_putptr(void *p);
#endif
int main(void)
{
	int x;
	void *t[] = {NULL, (void *)1, (void *)255, &x, (void *)main, (void *)-1L};
	setvbuf(stdout, NULL, _IONBF, 0);
	for (int i = 0; i < 6; i++)
		printf(" => %d\n", ft_putptr(t[i]));
	return 0;
}
