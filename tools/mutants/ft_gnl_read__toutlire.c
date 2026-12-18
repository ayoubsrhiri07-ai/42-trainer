/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_gnl_read.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/17 22:49:50 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/17 22:49:50 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

static int	has_newline(char *s)
{
	while (s && *s)
	{
		if (*s == '\n')
			return (1);
		s++;
	}
	return (0);
}

char	*ft_gnl_read(int fd, char *stash)
{
	char	*buf;
	ssize_t	n;

	n = 1;
	buf = malloc((size_t)BUFFER_SIZE + 1);
	if (!buf)
		n = -1;
	while (n > 0 && (!has_newline(stash) || 1))
	{
		n = read(fd, buf, BUFFER_SIZE);
		if (n > 0)
		{
			buf[n] = '\0';
			stash = ft_gnl_join(stash, buf);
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
