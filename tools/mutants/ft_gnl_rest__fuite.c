/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_gnl_rest.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/17 22:49:53 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/17 22:49:53 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

char	*ft_gnl_rest(char *stash)
{
	char	*rest;
	size_t	i;

	i = 0;
	while (stash && stash[i] && stash[i] != '\n')
		i++;
	rest = NULL;
	if (stash && stash[i] == '\n' && stash[i + 1])
		rest = ft_gnl_join(NULL, stash + i + 1);
	return (rest);
}
