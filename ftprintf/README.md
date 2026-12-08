*This project has been created as part of the 42 curriculum by asrhiri.*

# ft_printf

## Description

`ft_printf` is a re-implementation of the libc `printf()` function, packaged as a
static library (`libftprintf.a`). It handles the conversions `c s p d i u x X %`
and returns the number of characters printed, or `-1` on a write error.
There is no buffer: every character goes straight to `write(1, ...)`.

## Instructions

```sh
make        # build libftprintf.a
make clean  # remove .o files
make fclean # remove .o files and the library
make re     # rebuild from scratch
```

Use it in your own program:

```c
#include "ft_printf.h"

int main(void)
{
	ft_printf("%s has %d %s, ptr %p, hex %x\n", "42", 3, "files", main, 255);
	return (0);
}
```

```sh
cc main.c -L. -lftprintf -I. && ./a.out
```

## Algorithm and data structure

- **Parsing**: one linear pass over the format string. A normal character is
  written as is. A `%` makes the next character the conversion, which a
  dispatcher (`ft_convert`) maps to the right print function. No intermediate
  string or buffer is built, so memory use is constant and nothing has to be
  freed.
- **Variadic arguments**: a single `va_list` is read with `va_arg`, with the
  type the conversion expects (`int` for `c d i`, `unsigned int` for `u x X`,
  `char *` for `s`, `void *` for `p`). It is passed by pointer so every helper
  advances the same list.
- **Numbers**: one recursive function `ft_putnbr_base(n, base)` prints any
  unsigned number in any base (the base length is the length of the base
  string). It prints `n / base` first, then the digit `n % base`, so digits
  come out in the right order without a temporary array. `%d` adds the `-`
  sign and works on a `long` so that `INT_MIN` can be negated safely. `%p` is
  `0x` + the address in base 16 (`(nil)` for `NULL`, like glibc).
- **Return value**: every helper returns how many characters it wrote, or `-1`
  if `write` failed; `ft_printf` sums them and stops at the first error.

This design was chosen because it is the simplest one that is complete: each
function does one thing, the recursion depth is at most 64 (bits of a
pointer in base 2), and adding a conversion means adding one line in the
dispatcher.

## Resources

- `man 3 printf`, `man 3 stdarg`, `man 2 write`
- [cppreference – printf](https://en.cppreference.com/w/c/io/fprintf)
- [cppreference – variadic arguments](https://en.cppreference.com/w/c/variadic)

### AI usage

AI (Claude) was used to generate a first version of the code and a training
kit of small exercises (putchar, putstr, putnbr, base conversion, pointer,
mini printf). All the code was then read, rewritten when needed, tested
against the real `printf` and explained by me before submission.
