#include "get_next_line.h"

static char	*fill_stash(int fd, char *stash)
{
	char	*buf;
	ssize_t	n;

	buf = malloc((size_t)BUFFER_SIZE + 1);
	n = 1;
	if (!buf)
		n = -1;
	while (n > 0 && !gnl_strchr(stash, '\n'))
	{
		n = read(fd, buf, BUFFER_SIZE);
		if (n > 0)
		{
			buf[n] = '\0';
			stash = gnl_strjoin(stash, buf);
			if (!stash)
				n = -1;
		}
	}
	free(buf);
	if (n >= 0)
		return (stash);
	free(stash);
	return (NULL);
}

static char	*g_stash;

char	*get_next_line(int fd)
{
	char	*line;

	if (fd < 0 || BUFFER_SIZE <= 0)
		return (NULL);
	g_stash = fill_stash(fd, g_stash);
	if (!g_stash)
		return (NULL);
	line = gnl_get_line(g_stash);
	if (!line)
	{
		free(g_stash);
		g_stash = NULL;
		return (NULL);
	}
	g_stash = gnl_next_stash(g_stash);
	return (line);
}
