/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   gnl_next_stash.c                                   :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/17 10:00:00 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/17 10:00:00 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

char	*gnl_next_stash(char *stash)
{
	char	*rest;
	size_t	start;
	size_t	len;

	start = 0;
	while (stash && stash[start] && stash[start] != '\n')
		start++;
	if (!stash || !stash[start] || !stash[start + 1])
	{
		free(stash);
		return (NULL);
	}
	start++;
	len = 0;
	while (stash[start + len])
		len++;
	rest = malloc(len + 1);
	if (rest)
	{
		rest[len] = '\0';
		while (len--)
			rest[len] = stash[start + len];
	}
	free(stash);
	return (rest);
}
