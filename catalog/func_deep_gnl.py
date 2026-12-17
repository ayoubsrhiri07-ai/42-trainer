"""Approfondissements (« pourquoi on ecrit ca ») des cours get_next_line. Meme format que func_deep_p1.py."""
from .func_deep import deep

deep("gnl_strchr", 3, "Le prototype de `strchr` : `const char *` en entrée (on ne modifie rien), `char *` en sortie (pour que l'appelant puisse s'en servir).")
deep("gnl_strchr", 5, "Dans `get_next_line`, la boucle est `while (!gnl_strchr(stash, '\\n'))` : au premier tour `stash` vaut `NULL`. Sans ce test, `*s` lit l'adresse 0 → segfault.")
deep("gnl_strchr", 7, "`*s` vaut 0 sur le `'\\0'` : la boucle s'arrête à la fin de la chaîne.")
deep("gnl_strchr", 9, "`(char)c` : `c` arrive en `int`, on le ramène à un `char` pour comparer octet à octet, comme la vraie `strchr`.")
deep("gnl_strchr", 11, "On avance le pointeur lui-même (pas d'indice) : `s` est une copie locale, l'appelant ne voit pas la différence.")
deep("gnl_strchr", 13, "Cas rare mais standard : `strchr(s, '\\0')` renvoie l'adresse de la fin de la chaîne.")
deep("gnl_strchr", 15, "Ni trouvé dans la boucle, ni `'\\0'` cherché.")

deep("gnl_strjoin", 3, "Dans le vrai projet, ce helper va dans `get_next_line_utils.c`. Son contrat (il **libère** `stash`) est ce qui rend `stash = gnl_strjoin(stash, buf);` sans fuite.")
deep("gnl_strjoin", 5, "`size_t` : le type des tailles (jamais négatif), celui qu'attend `malloc`.")
deep("gnl_strjoin", 9, "`stash && stash[a]` : si `stash` est `NULL`, le `&&` s'arrête avant de lire `stash[a]` (évaluation paresseuse).")
deep("gnl_strjoin", 12, "`buf` n'est jamais `NULL` dans `get_next_line`, mais le test ne coûte rien.")
deep("gnl_strjoin", 15, "Exemple : `\"ab\"` + `\"cd\"` → 2 + 2 + 1 = 5 cases : `a b c d \\0`.")
deep("gnl_strjoin", 16, "Le contrat dit « `stash` est toujours libéré » : l'appelant perd sa réserve, mais pas de fuite. `get_next_line` renverra `NULL`.")
deep("gnl_strjoin", 21, "On peut poser le `'\\0'` avant de remplir : on connaît déjà la longueur finale.")
deep("gnl_strjoin", 22,
     "`while (b--)` : le test utilise l'ancienne valeur de `b`, puis la diminue. Pour b = 2 :\n"
     "test 2 (vrai), b = 1 : res[a + 1] = buf[1]\n"
     "test 1 (vrai), b = 0 : res[a + 0] = buf[0]\n"
     "test 0 (faux) : fin. Deux lignes au lieu d'une boucle avec un indice en plus (la norme limite à 25 lignes).")
deep("gnl_strjoin", 24, "Les caractères de `stash` vont aux indices 0 à `a - 1`, ceux de `buf` de `a` à `a + b - 1`.")
deep("gnl_strjoin", 26, "`free(NULL)` ne fait rien : pas besoin de tester `stash` avant.")
deep("gnl_strjoin", 27, "Coût : chaque `read` recopie toute la réserve. Avec `BUFFER_SIZE=1` et une ligne de 10 000 caractères, ça fait ~50 millions de copies : lent mais correct.")

deep("gnl_get_line", 3, "`const` : on ne fait que lire la réserve ; c'est `gnl_next_stash` qui la modifiera.")
deep("gnl_get_line", 5, "Trois variables : la norme impose de les déclarer en haut de la fonction.")
deep("gnl_get_line", 9, "C'est le signal de fin de `get_next_line` : réserve vide + `read` qui renvoie 0 → `NULL`.")
deep("gnl_get_line", 11, "La boucle s'arrête sur `\\n` **ou** sur `'\\0'` : elle marche aussi pour la dernière ligne sans `\\n`.")
deep("gnl_get_line", 14, "`\"ab\\ncd\"` : la boucle s'arrête à l'indice 2 (`\\n`), `len` passe à 3 → `\"ab\\n\"`.")
deep("gnl_get_line", 16, "Le `+ 1` est pour le `'\\0'`, pas pour le `\\n` (déjà compté dans `len`).")
deep("gnl_get_line", 19, "Copie simple, caractère par caractère.")
deep("gnl_get_line", 25, "Après la boucle, `i == len` : c'est l'indice juste après le dernier caractère copié.")
deep("gnl_get_line", 26, "La ligne appartient maintenant à l'appelant (le `main` de test ou le programme qui utilise `get_next_line`).")

deep("gnl_next_stash", 3, "Contrat symétrique de `gnl_strjoin` : la réserve passée est **toujours** libérée, on écrit donc `stash = gnl_next_stash(stash);`.")
deep("gnl_next_stash", 5, "`start` et `len` en `size_t`, comme les indices de chaînes.")
deep("gnl_next_stash", 9, "Même boucle que dans `gnl_get_line` : on retrouve la fin de la ligne qui vient d'être rendue.")
deep("gnl_next_stash", 12,
     "Ordre des tests important : `!stash` d'abord (sinon `stash[start]` plante), puis `!stash[start]` (pas de `\\n`), puis `!stash[start + 1]` (le `\\n` est le dernier caractère).\n"
     "Renvoyer `NULL` (et pas `\"\"`) évite de garder une chaîne vide allouée à la fin du fichier.")
deep("gnl_next_stash", 17, "`start` pointait sur le `\\n` ; `start + 1` est le premier caractère de la ligne suivante.")
deep("gnl_next_stash", 18, "On compte à partir de `start` : `stash[start + len]`.")
deep("gnl_next_stash", 21, "Une copie neuve, exactement à la bonne taille.")
deep("gnl_next_stash", 22, "Si le `malloc` échoue, on ne copie rien mais on libère quand même `stash` : `get_next_line` perd la suite du fichier, sans fuite.")
deep("gnl_next_stash", 28, "Sans ce `free`, chaque ligne lue laisserait une réserve orpheline.")
deep("gnl_next_stash", 29, "`NULL` si le `malloc` a échoué : la réserve est simplement vide pour le prochain appel.")

deep("get_next_line", 3, "`static` devant une **fonction** = « privée à ce fichier ». Rien à voir avec une variable `static` : ici, c'est seulement pour ne pas exporter le nom.")
deep("get_next_line", 5, "`ssize_t` (signed size_t) : le type de retour de `read`. Un `size_t` ne pourrait pas valoir -1.")
deep("get_next_line", 8, "`(size_t)BUFFER_SIZE + 1` : le cast évite un débordement d'`int` si `BUFFER_SIZE` est énorme. Le tampon est libéré à chaque appel : il ne garde rien, c'est la réserve qui garde.")
deep("get_next_line", 9, "Petite astuce pour un seul chemin de sortie : pas de `return` au milieu, donc pas d'oubli de `free`.")
deep("get_next_line", 12,
     "C'est la règle « lis le moins possible » du sujet. Sur un tube ou l'entrée standard, un `read` de trop **attend** que quelqu'un écrive : "
     "si on lisait jusqu'à la fin avant de rendre la première ligne, le programme resterait bloqué.")
deep("get_next_line", 14, "`read(fd, buf, BUFFER_SIZE)` peut lire **moins** que `BUFFER_SIZE` (fin du fichier, tube, terminal). On utilise toujours `n`, jamais `BUFFER_SIZE`, pour savoir combien d'octets sont valides.")
deep("get_next_line", 15, "`buf[n] = '\\0'` : `read` ne termine pas les chaînes, il copie des octets. Sans ce `'\\0'`, `gnl_strjoin` lirait trop loin.")
deep("get_next_line", 23, "Le tampon ne sert qu'à transporter les octets de `read` vers la réserve.")
deep("get_next_line", 24, "`n == 0` (fin du fichier) n'est pas une erreur : la réserve contient peut-être la dernière ligne sans `\\n`.")
deep("get_next_line", 26, "Sur une erreur de `read`, on jette la réserve : le sujet demande `NULL` « en cas d'erreur ».")
deep("get_next_line", 30, "Avec `-D BUFFER_SIZE=42`, le compilateur remplace `BUFFER_SIZE` par 42 partout. Sans `-D`, c'est la valeur par défaut du `#ifndef BUFFER_SIZE` du `.h`.")
deep("get_next_line", 32,
     "Une variable locale normale disparaît à la fin de l'appel. Une variable locale **`static`** vit pendant tout le programme, "
     "mais n'est visible que dans cette fonction. Elle est initialisée **une seule fois** (à `NULL` par défaut).\n"
     "C'est exactement ce qu'il faut : le reste du dernier `read` doit survivre jusqu'au prochain appel.")
deep("get_next_line", 33, "`line` est alloué par `gnl_get_line` ; il change de propriétaire en sortant de la fonction.")
deep("get_next_line", 35, "`BUFFER_SIZE <= 0` : `read(fd, buf, 0)` renverrait 0, on croirait à une fin de fichier. Autant refuser tout de suite.")
deep("get_next_line", 37, "La réserve passe dans `fill_stash` et ressort (éventuellement réallouée) : on la réaffecte.")
deep("get_next_line", 40, "`gnl_get_line` ne renvoie `NULL` que si la réserve est vide ou si `malloc` échoue. Dans les deux cas, on remet `stash` à `NULL` pour repartir propre.")
deep("get_next_line", 47, "Si la ligne était la dernière, `gnl_next_stash` libère la réserve et renvoie `NULL` : plus aucune mémoire ne reste allouée à la fin du fichier.")
deep("get_next_line", 48, "Le comportement est indéfini si le fichier change entre deux appels, ou si on change de fd sans avoir fini le premier (partie obligatoire) : c'est le bonus qui gère plusieurs fd.")

deep("get_next_line_bonus", 3, "Bonne nouvelle : passer au bonus ne touche presque rien. Tout le travail est fait par réserve, pas par fd.")
deep("get_next_line_bonus", 30, "Fichiers rendus : `get_next_line_bonus.c`, `get_next_line_utils_bonus.c`, `get_next_line_bonus.h`.")
deep("get_next_line_bonus", 32,
     "`FD_MAX` vient du `.h` (1024 ici, souvent la limite d'un système). Le tableau entier est `static`, donc **une seule** variable statique : c'est ce que demande le sujet.\n"
     "Une autre solution est une liste chaînée (fd, réserve), plus économe mais plus longue à écrire.")
deep("get_next_line_bonus", 33, "Rien ne change pour la ligne.")
deep("get_next_line_bonus", 35, "fd 3, 4 et 5 dans l'exemple du sujet ; un fd de 5000 sortirait du tableau.")
deep("get_next_line_bonus", 37, "`stash[fd]` se comporte comme l'ancienne variable `stash`, mais il y en a une par fd.")
deep("get_next_line_bonus", 40, "Si un fd est fini, seule **sa** case repasse à `NULL` ; les autres fd gardent leur réserve.")
deep("get_next_line_bonus", 47, "On peut lire fd 3, puis fd 4, puis fd 3 : chaque réserve reprend où elle en était.")
