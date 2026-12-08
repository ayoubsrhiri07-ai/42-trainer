/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_printf.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: asrhiri <asrhiri@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/12/08 12:00:00 by asrhiri           #+#    #+#             */
/*   Updated: 2026/12/08 12:00:00 by asrhiri          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

static int	ft_unknown(char c)
{
	if (ft_putchar('%') == -1 || ft_putchar(c) == -1)
		return (-1);
	return (2);
}

static int	ft_convert(char c, va_list *ap)
{
	if (c == 'c')
		return (ft_putchar(va_arg(*ap, int)));
	if (c == 's')
		return (ft_putstr(va_arg(*ap, char *)));
	if (c == 'p')
		return (ft_putptr(va_arg(*ap, void *)));
	if (c == 'd' || c == 'i')
		return (ft_putnbr(va_arg(*ap, int)));
	if (c == 'u')
		return (ft_putnbr_base(va_arg(*ap, unsigned int), "0123456789"));
	if (c == 'x')
		return (ft_putnbr_base(va_arg(*ap, unsigned int), "0123456789abcdef"));
	if (c == 'X')
		return (ft_putnbr_base(va_arg(*ap, unsigned int), "0123456789ABCDEF"));
	if (c == '%')
		return (ft_putchar('%'));
	return (ft_unknown(c));
}

int	ft_printf(const char *format, ...)
{
	va_list	ap;
	int		count;
	int		ret;

	if (!format)
		return (-1);
	va_start(ap, format);
	count = 0;
	ret = 0;
	while (*format && ret != -1)
	{
		if (*format == '%' && *(format + 1))
			ret = ft_convert(*(++format), &ap);
		else if (*format == '%')
			ret = -1;
		else
			ret = ft_putchar(*format);
		count += ret;
		format++;
	}
	va_end(ap);
	if (ret == -1)
		return (-1);
	return (count);
}
