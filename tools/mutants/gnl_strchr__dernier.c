#include "get_next_line.h"

char	*gnl_strchr(const char *s, int c)
{
	if (!s)
		return (NULL);
	while (*s)
	{
		s++;
		if (*s == (char)c)
			return ((char *)s);
	}
	if ((char)c == '\0')
		return ((char *)s);
	return (NULL);
}
