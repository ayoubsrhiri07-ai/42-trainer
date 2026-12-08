/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_print_utils.c                                   :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/08 12:00:00 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/08 12:00:00 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

int	ft_putchar(char c)
{
	return (write(1, &c, 1));
}

int	ft_putstr(char *s)
{
	int	len;

	if (!s)
		return (ft_putstr("(null)"));
	len = 0;
	while (s[len])
		len++;
	return (write(1, s, len));
}

int	ft_putnbr_base(unsigned long long n, char *base)
{
	unsigned long long	blen;
	int					count;

	blen = 0;
	while (base[blen])
		blen++;
	count = 0;
	if (n >= blen)
	{
		count = ft_putnbr_base(n / blen, base);
		if (count == -1)
			return (-1);
	}
	if (ft_putchar(base[n % blen]) == -1)
		return (-1);
	return (count + 1);
}

int	ft_putnbr(long long n)
{
	int	ret;

	if (n >= 0)
		return (ft_putnbr_base(n, "0123456789"));
	if (ft_putchar('-') == -1)
		return (-1);
	ret = ft_putnbr_base(-n, "0123456789");
	if (ret == -1)
		return (-1);
	return (ret + 1);
}

int	ft_putptr(void *p)
{
	int	ret;

	if (!p)
		return (ft_putstr("(nil)"));
	if (ft_putstr("0x") == -1)
		return (-1);
	ret = ft_putnbr_base((unsigned long long)p, "0123456789abcdef");
	if (ret == -1)
		return (-1);
	return (ret + 2);
}
