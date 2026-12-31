## Quatre-vingt-quatre {#S1}

:::presentation
Un nombre de ton article te surprend, et tu ne sais plus quel essai l'a produit. Tu apprends à garder la trace de chaque essai, à montrer toutes les graines, à vérifier qu'un autre peut tout refaire, et à répartir des heures de calcul limitées.
:::

:::objectifs
- Noter un essai pour pouvoir le retrouver et le relancer.
- Montrer ce que le hasard des graines fait aux résultats.
- Dire ce qu'il faut fixer en plus du code.
- Passer d'un nombre d'heures à un plan d'essais.
:::

## Une ligne par essai {#S2}

:::definition id=def-ligne titre="La ligne d'un essai"
Une ligne contient la question posée, la version du code, les versions de Python et des bibliothèques, l'empreinte des données, les réglages, la graine, la machine, la durée, le résultat et ce que l'on en conclut. Un essai planté a aussi sa ligne, avec son erreur et sa durée.
:::

Trois endroits suffisent. Les données brutes sont en lecture seule. Le code a un historique de versions. Le carnet relie les deux aux résultats, et garde les raisons de tes choix.

Une ligne fausse ne s'efface pas : on ajoute une correction datée. Un tableau déjà envoyé s'appuyait peut-être sur elle.

:::methode titre="Avant de lancer, sur ton ordinateur"
1. Écris la liste des bibliothèques et de leurs versions dans un fichier, `libs.txt`.
2. Enregistre le code, les réglages et cette liste avec Git, l'outil qui garde l'historique des versions. Un enregistrement s'appelle un commit.
3. Lis l'identifiant du commit : il désigne cette version, et elle seule.
4. Vérifie qu'aucun fichier suivi n'a changé depuis.
:::

Voici ces quatre gestes, dans un terminal. La dernière commande n'affiche rien si tout est enregistré.

```text
python -m pip freeze > libs.txt
git add score.py reglages.json
git add libs.txt
git commit -m "Corrige le score"
git rev-parse HEAD
git status --short -uno
```

Ce programme écrit ensuite une ligne par essai. `essai` est ta fonction : elle reçoit une graine et rend un score. `SHA-256` est une vraie empreinte, fournie avec Python.

```python
import csv
import hashlib
import platform
import subprocess
import time

def sha(nom):
    with open(nom, "rb") as f:
        brut = f.read()
    h = hashlib.sha256(brut)
    return h.hexdigest()

def commit():
    cmd = "git rev-parse HEAD"
    s = subprocess.check_output(
        cmd.split(), text=True)
    return s.strip()

def noter(but, graine, essai):
    lg = [but, commit()]
    lg += [platform.python_version()]
    lg += [sha("libs.txt")]
    lg += [sha("donnees.csv")]
    lg += [sha("reglages.json")]
    lg += [graine]
    lg += [platform.node()]
    t = time.time()
    try:
        score = essai(graine)
        etat = "fini"
    except Exception as e:
        score = ""
        etat = repr(e)
    duree = time.time() - t
    lg += [round(duree)]
    lg += [score, etat]
    with open("carnet.csv", "a",
              newline="",
              encoding="utf-8") as f:
        csv.writer(f).writerow(lg)
```

La version et les empreintes sont lues avant l'essai : si un fichier change pendant le calcul, la ligne décrit encore ce qui était là au départ. `platform.node()` donne le nom de la machine. Le mode `"a"` ajoute à la fin, sans effacer.

Deux lignes inventées, avec des empreintes raccourcies :

```text
B bat A ?,a1f3,3.12.4,77e0,
9c2b,51d8,7,poste-2,14400,81.2,
fini

B bat A ?,a1f3,3.12.4,77e0,
9c2b,51d8,8,poste-2,10800,,
MemoryError()
```

Le deuxième essai a coûté trois heures et n'a pas de score. Sa case est vide, elle ne contient pas zéro. Il reste à écrire à la main ce que tu conclus de chaque essai, en face de sa ligne.

:::attention
Si la machine s'éteint d'un coup, ce programme n'écrit rien. Pour des essais longs, ajoute aussi une ligne « lancé » avant le calcul : un « lancé » sans fin signale un essai perdu.
:::

:::methode titre="Trouver la version qui a tout changé"
Le score était juste à la version 0 et faux à la version 64. Teste la version 32. Si elle est juste, l'erreur est entrée après ; sinon, elle est entrée à la version 32 ou avant. Garde la bonne moitié et recommence. Six tests suffisent, car $64 = 2^6$, si l'erreur est restée depuis son arrivée.
:::

:::point id=P1 type=nombre reponse="3"
Un dossier contient 25 fichiers de résultats. Le carnet a 26 lignes, dont 4 essais plantés sans fichier. Chaque autre ligne a produit un fichier. Combien de fichiers n'ont aucune ligne ?
:::

## Montrer toutes les graines {#S3}

La graine est le nombre qui lance le hasard d'un programme. Ce hasard est un calcul : la même graine redonne la même suite, si le programme fait les mêmes tirages dans le même ordre.

:::python
```python
def suite(x, n):
    sortie = []
    for i in range(n):
        x = (5 * x + 3) % 16
        sortie.append(x)
    return sortie

print(suite(1, 4))
print(suite(1, 5)[1:])
```
:::

La première ligne affiche 8, 11, 10, 5. La seconde affiche 11, 10, 5, 12 : la graine est la même, mais un tirage de plus a été fait au début, et tout s'est décalé. Ajouter une ligne qui tire un nombre change donc la suite du programme. La graine va avec la version du code.

:::exemple titre="Un seul programme, deux fausses méthodes"
Quatre graines du même programme donnent 42, 48, 76 et 84. On forme deux groupes de deux au hasard. Quel écart entre les moyennes peut-on voir ?

--- solution ---

Il y a trois partages. 42 et 48 contre 76 et 84 : moyennes 45 et 80, écart 35. 42 et 76 contre 48 et 84 : 59 et 66, écart 7. 42 et 84 contre 48 et 76 : 63 et 62, écart 1. Une fois sur trois, le hasard fabrique un écart de 35 points.
:::

Peter Henderson et ses collègues l'ont montré en 2018 sur un vrai algorithme : avec dix essais qui ne diffèrent que par la graine, deux moyennes de cinq peuvent sembler venir de deux méthodes. Une autre équipe a répété 1 000 fois la comparaison d'un programme à lui-même, avec des groupes de 20 graines. Elle a vu de 0 à 5,1 % de fausses différences, selon le test et la tâche. Ce chiffre ne dit pas combien de vrais écarts seraient manqués.

:::attention
Annoncer la meilleure graine, c'est annoncer un nombre que le lecteur a peu de chances de retrouver. Écris combien d'essais étaient prévus, combien ont échoué, et montre tous les scores.
:::

:::point id=P2 type=nombre reponse="14"
Trois graines donnent 60, 66 et 84. De combien la meilleure dépasse-t-elle la moyenne des trois ?
:::

## Refaire du début à la fin {#S4}

Un fichier Jupyter est découpé en cellules, que l'on lance dans l'ordre que l'on veut. La mémoire garde tout ce qui a été lancé, même ce qui a été effacé depuis. D'où un contrôle simple : vider la mémoire, puis tout relancer de haut en bas.

:::definition id=def-empreinte titre="Empreinte"
L'empreinte d'un fichier est un nombre calculé sur tout son contenu. Si l'empreinte a changé, le contenu a changé. Si elle est la même, le contenu est très probablement le même, à condition que l'empreinte ait un nombre immense de valeurs possibles.
:::

L'écart entre deux empreintes ne mesure pas la taille du changement. Avec la petite empreinte des cartes, remplacer « ab » par « ac » fait passer de 859 à 860. Une vraie empreinte, comme `SHA-256`, est conçue pour changer fortement à la moindre modification.

Avec une empreinte trop courte, deux fichiers différents finissent par se ressembler. Prends 41 fichiers et 1 000 valeurs : il y a $41 \times 40 / 2 = 820$ paires, chacune avec une chance sur 1 000. On attend $0{,}82$ paire confondue en moyenne.

:::methode titre="Vérifier qu'un autre peut refaire"
1. Prends une machine vide, ou un dossier neuf avec une installation neuve de Python.
2. Récupère le commit noté dans la ligne, puis installe les versions de `libs.txt`.
3. Calcule l'empreinte des données et compare-la à celle de la ligne.
4. Relance avec la graine notée, et compare le score à l'écart que tu avais accepté.
:::

:::exemple titre="Même graine, autre résultat"
Une machine inventée garde trois chiffres après chaque opération. Elle additionne 1 000, 4, 4, 4 et −1 000. L'ordre compte-t-il ?

--- solution ---

De gauche à droite, 1 004 est arrondi à 1 000, trois fois de suite. Le résultat est 0. En commençant par les petits, on obtient 12, puis 1 012 arrondi à 1 010, puis 10. Le résultat exact est 12. Un vrai ordinateur garde bien plus de chiffres, mais il arrondit aussi. Quand plusieurs processeurs se partagent une somme, l'ordre peut changer d'une fois à l'autre.
:::

Il faut donc dire ce que « pareil » veut dire : un écart accepté, choisi avant de comparer.

Une étude publiée en 2019 a relancé environ 864 000 fichiers Jupyter trouvés sur GitHub, un site où l'on partage du code. Près de 24 % sont allés au bout, et 4 % ont redonné les mêmes résultats. D'autres articles qui la citent écrivent 20 % ou 25 %, et 5 %. Sa définition de « même résultat » est très stricte, et sa façon de relancer les fichiers est discutée. L'ordre de grandeur reste utile : aller au bout et redonner les mêmes nombres sont deux choses différentes.

:::point id=P3 type=nombre reponse="24"
Cellule 1 : `n = 20`. Cellule 2 : `n = n + 4`, lancée trois fois pendant ta séance. Un camarade lance chaque cellule une fois, de haut en bas. Que vaut son `n` ?
:::

## Tenir un budget de calcul {#S5}

:::methode titre="Des heures au plan"
1. Mets une réserve de côté pour les pannes.
2. Retire le prix du choix des réglages.
3. Divise le reste par le prix d'une graine, toutes méthodes comprises.
4. Si le nombre de graines est trop petit pour l'effet cherché, change le plan avant de lancer.
:::

Avant tout cela, lance un essai complet de quelques minutes sur un tout petit cas. Il passe par toutes les lignes, y compris celle qui écrit le fichier de résultats.

:::propriete id=prop-tours titre="Chaque tour coûte autant que le premier"
Un tournoi part de $n$ réglages, avec $h$ heures par essai. À chaque tour, on garde la moitié, on double la durée, et chaque essai repart de zéro. Si $n = 2^k$, il faut $k$ tours pour qu'il reste un réglage, et le total vaut $k \times n \times h$ heures.
:::

:::demonstration de=prop-tours
Après $j$ éliminations, il reste $n / 2^j$ réglages. Comme on repart de zéro, un essai coûte toute sa durée, $2^j h$ heures. Le tour coûte $\frac{n}{2^j} \times 2^j h = n h$ : le facteur $2^j$ se simplifie. On passe de $2^k$ réglages à un seul en $k$ divisions par deux, donc en $k$ tours. Le total est $k$ fois $n h$.
:::

Avec 32 réglages et une heure au premier tour, cela fait $5 \times 32 = 160$ heures. Donner tout de suite aux 32 réglages la durée du dernier tour, 16 heures, en coûterait 512.

Si l'on reprend les essais sauvegardés au lieu de repartir de zéro, on ne paie que la durée ajoutée. Chaque tour après le premier coûte alors $n h / 2$. Ici : $32 + 4 \times 16 = 96$ heures.

:::attention
Le tournoi suppose que le classement du début ressemble à celui de la fin. Exemple inventé : après 1 heure, A est à 60 et B à 45 ; après 8 heures, A est à 70 et B à 88. Un premier tour d'une heure élimine le meilleur. Lance quelques essais longs pour voir quand les courbes se croisent.
:::

Le prix annoncé dans l'article a deux parties : celui du dernier tableau, et celui de toute la recherche, essais abandonnés compris. La colonne « durée » du carnet donne les deux.

:::point id=P4 type=nombre reponse="15"
Tu as 100 heures, dont 10 % de réserve. Tu compares deux méthodes, et un essai dure 3 heures. Combien de graines par méthode ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Je n'ai pas retrouvé votre résultat »"
Une lectrice a relancé ton code. Elle trouve 79, et ton article annonce 84. Que réponds-tu ?

--- solution ---

On raisonne dans l'ordre. A-t-elle la même version du code et la même empreinte de données ? Les mêmes versions des bibliothèques ? La même graine ? Si tout est égal, l'écart dépasse-t-il celui que l'on avait accepté pour les arrondis ?

Et si seule la graine diffère, 79 est-il parmi les scores publiés ? S'il est en dehors, c'est un signal, pas une preuve d'erreur. Avec dix graines publiées, une onzième tirée de la même façon sort de leur intervalle environ 2 fois sur 11 : elle a autant de chances que les autres d'être la plus haute ou la plus basse. On relance donc sa graine, on en ajoute d'autres, et on publie aussi son score.

En deux phrases : « Envoyez-moi votre version, l'empreinte de vos données et votre graine, je les compare à ma ligne du carnet. Si seule la graine change, je la relance avec d'autres et j'ajoute ces scores ; je corrige l'article si je trouve une erreur, ou si la conclusion change. »
:::

## Récapitulatif {#S7}

:::resume
- Une ligne par essai, les ratés compris.
- Une graine rejoue un essai. Elle ne prouve rien sur les autres.
- On montre toutes les graines, pas la meilleure.
- Refaire demande code, données, versions, réglages, graine et écart accepté.
- Un tournoi économise des heures, si le premier tour est assez long.
- Le budget protège d'abord la comparaison qui répond à la question.
:::

:::references
- [henderson-2018] couvre : l'effet de la seule graine sur la comparaison de deux moyennes. En anglais.
- [gep-pg-2018] couvre : en annexe, les fausses différences avec des groupes de 20 graines. En anglais.
- [pimentel-2019] couvre : la relance à grande échelle de fichiers Jupyter publics. En anglais.
- [arxiv-2509-23645] couvre : une autre citation de cette étude, avec 20 % de fichiers relancés sans erreur. En anglais.
- [arxiv-2504-16180] couvre : une autre citation de cette étude, avec 25 % et 5 %. En anglais.
:::
