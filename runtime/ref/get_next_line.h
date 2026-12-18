/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.h                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/17 22:49:46 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/17 22:49:46 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef GET_NEXT_LINE_H
# define GET_NEXT_LINE_H

# include <stdlib.h>
# include <unistd.h>

# ifndef BUFFER_SIZE
#  define BUFFER_SIZE 42
# endif

char	*ft_gnl_join(char *stash, char *buf);
char	*ft_gnl_read(int fd, char *stash);
char	*ft_gnl_line(char *stash);
char	*ft_gnl_rest(char *stash);
char	*get_next_line(int fd);

#endif
