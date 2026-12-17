/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   gnl_strjoin.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/17 10:00:00 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/17 10:00:00 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

char	*gnl_strjoin(char *stash, const char *buf)
{
	char	*res;
	size_t	a;
	size_t	b;

	a = 0;
	while (stash && stash[a])
		a++;
	b = 0;
	while (buf && buf[b])
		b++;
	res = malloc(a + b + 1);
	if (!res)
	{
		free(stash);
		return (NULL);
	}
	res[a + b] = '\0';
	while (b--)
		res[a + b] = buf[b];
	while (a--)
		res[a] = stash[a];
	free(stash);
	return (res);
}
