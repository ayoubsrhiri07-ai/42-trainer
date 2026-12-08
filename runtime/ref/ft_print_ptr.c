/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_print_ptr.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/08 14:41:07 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/08 14:41:07 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

int	ft_print_ptr(void *p)
{
	if (!p)
		return (ft_print_str("(nil)"));
	return (ft_print_str("0x") + ft_print_hex((unsigned long long)p, 0));
}
