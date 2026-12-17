#include "get_next_line.h"

static char	*fill_stash(int fd, char *stash)
{
	char	buf[BUFFER_SIZE + 1];
	ssize_t	n;

	n = 1;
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
	if (n >= 0)
		return (stash);
	free(stash);
	return (NULL);
}

char	*get_next_line(int fd)
{
	static char	*stash;
	char		*line;

	if (fd < 0 || BUFFER_SIZE <= 0)
		return (NULL);
	stash = fill_stash(fd, stash);
	if (!stash)
		return (NULL);
	line = gnl_get_line(stash);
	if (!line)
	{
		free(stash);
		stash = NULL;
		return (NULL);
	}
	stash = gnl_next_stash(stash);
	return (line);
}
