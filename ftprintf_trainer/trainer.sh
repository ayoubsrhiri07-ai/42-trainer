#!/bin/bash
# Trainer ft_printf : sujets progressifs + correction automatique contre le vrai printf.
cd "$(dirname "$0")" || exit 1
EX=(01_ft_putchar 02_ft_putstr 03_ft_putnbr 04_ft_putnbr_base 05_ft_putptr 06_ft_printf_exam 07_ft_printf_full)
TMP=.tmp
mkdir -p "$TMP"
touch .progress
G='\033[32m'; R='\033[31m'; Y='\033[33m'; N='\033[0m'

ex_name() {
	[[ "$1" =~ ^[1-7]$ ]] || { echo "Numéro d'exo entre 1 et ${#EX[@]}." >&2; exit 1; }
	echo "${EX[$1-1]}"
}

list() {
	echo "=== Trainer ft_printf ==="
	for i in "${!EX[@]}"; do
		if grep -qx "${EX[$i]}" .progress; then s="${G}OK${N}"; else s="${Y}..${N}"; fi
		echo -e " [$s] $((i + 1)). ${EX[$i]}"
	done
	echo
	echo "  ./trainer.sh sujet N      lire le sujet"
	echo "  ./trainer.sh test N       corriger rendu/<exo>/"
	echo "  ./trainer.sh exam         exo au hasard (pas encore réussi)"
	echo "  ./trainer.sh projet [dir] tester ton libftprintf.a (défaut ../ftprintf)"
	echo "  ./trainer.sh reset        remettre la progression à zéro"
}

# compile le test avec -DREF (vrai printf) et avec le code de l'élève, puis diff
run() {
	local ex=$1; shift
	cc -w -DREF "tests/$ex.c" -o "$TMP/ref" || return 1
	cc -w "tests/$ex.c" "$@" -o "$TMP/user" 2> "$TMP/err" || { echo -e "${R}KO compile :${N}"; cat "$TMP/err"; return 1; }
	"$TMP/ref" > "$TMP/ref.out"
	timeout 5 "$TMP/user" > "$TMP/user.out"
	local code=$?
	[ $code -ne 0 ] && { echo -e "${R}KO : crash ou timeout (code $code)${N}"; return 1; }
	if diff -a "$TMP/ref.out" "$TMP/user.out" > "$TMP/diff"; then
		echo -e "${G}OK : sortie et retours identiques au vrai printf${N}"
		return 0
	fi
	echo -e "${R}KO : différence (< attendu, > toi)${N}"
	cat -A "$TMP/diff" 2>/dev/null || cat "$TMP/diff"
	return 1
}

grade() {
	local ex; ex=$(ex_name "$1") || exit 1
	local files=(rendu/"$ex"/*.c)
	[ -e "${files[0]}" ] || { echo "Aucun .c dans rendu/$ex/"; return 1; }
	for f in "${files[@]}"; do
		cc -Wall -Wextra -Werror -fsyntax-only -I"rendu/$ex" "$f" || { echo -e "${R}KO : warnings (-Wall -Wextra -Werror)${N}"; return 1; }
	done
	echo "== $ex =="
	run "$ex" "${files[@]}" -I"rendu/$ex" && { grep -qx "$ex" .progress || echo "$ex" >> .progress; }
}

case "$1" in
	sujet) cat "sujets/$(ex_name "$2").txt" ;;
	test) grade "$2" ;;
	exam)
		todo=(); for e in "${EX[@]}"; do grep -qx "$e" .progress || todo+=("$e"); done
		[ ${#todo[@]} -eq 0 ] && { echo "Tout réussi. ./trainer.sh reset pour recommencer."; exit 0; }
		e=${todo[RANDOM % ${#todo[@]}]}
		cat "sujets/$e.txt"
		echo; echo "Quand fini : ./trainer.sh test $((10#${e:0:2}))" ;;
	projet)
		dir=${2:-../ftprintf}
		make -C "$dir" re > /dev/null || { echo -e "${R}KO : make a échoué${N}"; exit 1; }
		echo "== projet $dir =="
		run 07_ft_printf_full -L"$dir" -lftprintf
		make -C "$dir" fclean > /dev/null ;;
	reset) : > .progress; echo "Progression remise à zéro." ;;
	*) list ;;
esac
