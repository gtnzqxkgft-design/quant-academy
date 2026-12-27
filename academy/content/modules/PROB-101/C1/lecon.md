## Lister ce qui peut arriver {#S1}

:::presentation
Un quant passe ses journées à répondre à une question : quelles sont les chances ? Avant de calculer quoi que ce soit, il faut savoir de quoi l'on parle : la liste de ce qui peut arriver, et la partie de cette liste qui t'intéresse. Ce chapitre installe les objets de base des probabilités et trois règles de calcul : le total vaut $1$, on retire ce qui est compté deux fois, et on encadre ce qu'on ne connaît pas. Elles suffisent déjà pour lire une cote de pari comme une probabilité, repérer la marge d'un vendeur, évaluer deux protections qui dépendent des mêmes banques, et démonter plusieurs questions d'entretien.
:::

:::objectifs
- Écrire l'univers d'une expérience et compter les issues d'un événement sans en oublier.
- Traduire « et », « ou », « contraire » en signes, et écrire le contraire d'une phrase.
- Calculer avec le total $1$ et l'événement contraire.
- Passer d'une cote à une probabilité implicite et mesurer la marge.
- Calculer la probabilité de « $A$ ou $B$ », et encadrer celle de « $A$ et $B$ » quand on ignore leur lien.
:::

Les cours de SPY en 2025 viennent d'une donnée réelle, citée dans le chapitre. Toutes les autres probabilités, cotes et entreprises sont des exemples fictifs, avec des valeurs plausibles.

On lance un dé rouge et un dé bleu. Quelles sont les chances d'obtenir un total de $4$ ? La question en cache une autre : que compte-t-on ? Si l'on compte les totaux possibles, de $2$ à $12$, on en trouve $11$, mais ils n'ont pas du tout la même chance. Si l'on compte les couples (rouge ; bleu), on en trouve $36$, et aucun n'est favorisé.

:::definition id=def-univers titre="Issue, univers, événement"
Une **issue** est un résultat possible d'une expérience, décrit avec assez de détails pour ne rien confondre. L'**univers**, noté $\Omega$, est l'ensemble de toutes les issues. Un **événement** est une partie de l'univers : il est réalisé quand l'issue obtenue appartient à cette partie.
:::

Range les issues de deux dés dans une grille de $36$ cases : une ligne par valeur du dé rouge, une colonne par valeur du dé bleu. Chaque case est une issue. L'événement « la somme vaut $4$ » contient trois cases : $(1 ; 3)$, $(2 ; 2)$ et $(3 ; 1)$. Le double $(2 ; 2)$ ne compte qu'une fois, alors que « un $1$ et un $3$ » compte deux fois.

:::exemple titre="Deux notes de crédit"
Une agence examine deux emprunteurs, A et B. Pour chacun, elle peut relever la note (+), la maintenir (=) ou l'abaisser (−). Combien d'issues compte l'univers ? Combien abaissent au moins une note ?

--- solution ---

1. Une issue est un couple : la note de A, puis celle de B.
2. Trois cas pour A et, pour chacun, trois cas pour B : $3 \times 3 = 9$ issues.
3. Au moins une note abaissée : (− ; +), (− ; =), (− ; −), (+ ; −), (= ; −), soit $5$ issues.
:::

:::attention
L'univers n'est pas donné par la nature : on le choisit. Pour deux dés identiques, tu peux écrire $21$ paires ou $36$ couples. Mais les paires n'ont pas toutes la même chance : « un $5$ et un $6$ » se produit de deux façons, « deux $6$ » d'une seule. Choisis des issues qui se valent chaque fois que c'est possible.
:::

:::point id=P1 type=nombre reponse="10"
On tire un numéro de $1$ à $5$, on le note, on le remet, puis on en tire un second. Une issue est le couple (premier ; second). Combien d'issues réalisent l'événement « le second numéro est **strictement** plus grand que le premier » ?
:::

## Et, ou, non {#S2}

Un contrat financier, une condition en Python et une phrase d'énoncé se construisent avec les trois mêmes mots.

:::definition id=def-operations titre="Et, ou, non"
Soit $A$ et $B$ deux événements.

- L'**intersection** $A \cap B$, « $A$ et $B$ », est réalisée quand les deux arrivent.
- La **réunion** $A \cup B$, « $A$ ou $B$ », est réalisée quand au moins un des deux arrive, y compris les deux.
- Le **complémentaire** $\overline{A}$, « non $A$ » ou contraire de $A$, est réalisé quand $A$ n'arrive pas.
:::

Le « ou » mathématique accepte les deux à la fois. Un contrat qui verse $100$ € « si l'action finit au-dessus de $50$ € ou si le pétrole baisse » verse donc $100$ € quand les deux conditions sont remplies.

:::exemple titre="Le contraire de « au moins un »"
Un prêteur suit trois prêts. Quel est le contraire de « au moins un prêt est en défaut » ?

--- solution ---

1. La phrase accepte $1$, $2$ ou $3$ défauts.
2. Tout le reste : $0$ défaut.
3. Le contraire est « aucun prêt n'est en défaut ». Attention : ce n'est pas « exactement un prêt est en défaut », ni « les trois prêts sont en défaut ».
:::

:::propriete id=prop-contraire-reunion titre="Contraire d'un « ou », contraire d'un « et »"
Le contraire de « $A$ ou $B$ » est « ni $A$ ni $B$ », et le contraire de « $A$ et $B$ » est « il en manque au moins un » :
$$\overline{A \cup B} = \overline{A} \cap \overline{B}$$
$$\overline{A \cap B} = \overline{A} \cup \overline{B}$$
:::

:::demonstration de=prop-contraire-reunion
**Idée.** Vérifier que les deux écritures acceptent exactement les mêmes issues. Une issue n'est pas dans $A \cup B$ quand elle n'est ni dans $A$ ni dans $B$ : elle est donc dans $\overline{A}$ et dans $\overline{B}$ à la fois. Et si elle est dans $\overline{A}$ et dans $\overline{B}$, elle n'est dans aucun des deux. La seconde égalité s'obtient en appliquant la première à $\overline{A}$ et $\overline{B}$, puis en prenant les contraires.
:::

:::definition id=def-incompatibles titre="Événements incompatibles"
Deux événements sont **incompatibles** quand ils ne peuvent pas arriver ensemble : $A \cap B = \varnothing$, l'ensemble vide.
:::

:::attention
Incompatible ne veut pas dire contraire. « A gagne le match » et « B gagne le match » sont incompatibles, mais un match nul les laisse faux tous les deux. Deux événements contraires sont incompatibles **et** l'un des deux arrive toujours.
:::

Ces signes servent à ranger les erreurs d'un détecteur. Sur $1\,000$ paiements, un logiciel lance $45$ alertes ; $20$ paiements sont frauduleux, dont $15$ sont en alerte. Alertes sans fraude : $45 - 15 = 30$. Fraudes sans alerte : $20 - 15 = 5$. Ce sont deux erreurs différentes, avec deux coûts différents.

:::point id=P2 type=ensemble reponse="{16 ; 17 ; 19 ; 20}"
On tire au hasard un entier de $1$ à $20$. $A$ : « c'est un multiple de $3$ ». $B$ : « il est supérieur ou égal à $15$ ». Écris les issues de $\overline{A} \cap B$. Écris l'ensemble comme $\{1 ; 2\}$.
:::

## Une balance de 0 à 1 {#S3}

Lance un dé équilibré $20$ fois : tu obtiendras peut-être $1$ six, peut-être $6$. Lance-le $6\,000$ fois : la fréquence des six sera proche de $\dfrac{1}{6}$, sans tomber juste. Une **probabilité** est ce nombre vers lequel la fréquence se stabilise à la longue. Elle ne promet rien pour un lancer, ni même un compte exact pour mille.

:::definition id=def-probabilite titre="Loi de probabilité sur un univers fini"
On attribue à chaque issue un nombre compris entre $0$ et $1$, sa probabilité, de façon que le total vaille $1$. La **probabilité d'un événement** $A$, notée $P(A)$, est la somme des probabilités de ses issues.
:::

:::propriete id=prop-contraire titre="Probabilité du contraire"
Pour tout événement $A$ : $P(\overline{A}) = 1 - P(A)$.
:::

:::demonstration de=prop-contraire
**Idée.** Chaque issue est dans $A$ ou dans $\overline{A}$, jamais dans les deux. En additionnant les probabilités de toutes les issues, on obtient $1$. En les regroupant, on obtient $P(A) + P(\overline{A})$. Donc $P(A) + P(\overline{A}) = 1$.
:::

:::exemple titre="Au moins deux défauts"
Sur trois prêts, il n'y a aucun défaut avec une probabilité de $0{,}94$ et exactement un avec une probabilité de $0{,}05$. Quelle est la probabilité d'au moins deux défauts ?

--- solution ---

Les trois cas « aucun », « un » et « au moins deux » couvrent tout, sans se recouvrir. Leur total vaut $1$, donc $P = 1 - 0{,}94 - 0{,}05 = 0{,}01$, soit $1\ \%$.
:::

Un site de paris n'affiche pas des probabilités, mais des cotes. Une cote décimale de $2{,}50$ veut dire : pour $1$ € misé, le site rend $2{,}50$ € si l'événement arrive, mise comprise, et rien sinon.

:::propriete id=prop-cote titre="Probabilité implicite d'une cote"
Une cote décimale $c$ serait au juste prix si l'événement avait une probabilité de $\dfrac{1}{c}$. Ce nombre s'appelle la **probabilité implicite**.
:::

:::demonstration de=prop-cote
**Idée.** Au juste prix, on récupère en moyenne ce que l'on a misé. Sur $100$ paris de $1$ €, on mise $100$ €. Si l'événement a une probabilité $p$, il arrive environ $100p$ fois et rend chaque fois $c$ €, soit $100pc$ € en tout. L'égalité $100pc = 100$ donne $p = \dfrac{1}{c}$.
:::

Quand on additionne les probabilités implicites de toutes les issues d'un match, on trouve plus de $100\ \%$. L'excédent est la **marge** du site. Avec des cotes de $1{,}80$ et de $2{,}00$ sur un match de tennis, la somme vaut $55{,}6 + 50 = 105{,}6\ \%$ : la marge est de $5{,}6$ points. Un teneur de marché (*market maker*) vit du même écart, en achetant un peu au-dessous du juste prix et en vendant un peu au-dessus.

:::finance faits="spy_2025_nb_hausses,spy_2025_nb_baisses,spy_2025_nb_rendements"
En 2025, SPY, un fonds qui suit les grandes actions américaines, a monté pendant 143 séances et baissé pendant 107, sur 250 séances. La fréquence des hausses vaut $\dfrac{143}{250} = 57{,}2\ \%$. C'est une fréquence passée, pas la probabilité de monter demain : une autre année donnerait un autre nombre, et rien n'oblige l'année suivante à ressembler à celle-ci. Estimer une probabilité à partir d'observations, et dire avec quelle marge d'erreur, est une grande partie du travail d'un quant.
:::

:::attention
Deux événements contraires ont des probabilités dont la somme vaut $1$. La réciproque est fausse. Avec un dé, « le résultat est pair » et « le résultat vaut au plus $3$ » ont chacun une probabilité de $0{,}5$, mais un $2$ réalise les deux et un $5$ n'en réalise aucun.
:::

:::point id=P3 type=nombre reponse="2.5" tolerance="0.05"
Exemple fictif. Pour un match à deux issues, un site affiche une cote de $1{,}60$ pour A et de $2{,}50$ pour B, mise comprise. De combien de points de pourcentage la somme des deux probabilités implicites dépasse-t-elle $100$ ?
:::

## Ne pas compter deux fois {#S4}

:::python
```python
n = 0
for k in range(1, 61):
    if k%4 == 0 or k%6 == 0:
        n = n + 1
print(n)
```
```sortie
20
```
:::

De $1$ à $60$, il y a $15$ multiples de $4$ et $10$ multiples de $6$. Pourtant, le programme trouve $20$ nombres, pas $25$ : les cinq multiples de $12$ sont dans les deux listes, et `or` ne les compte qu'une fois.

:::propriete id=prop-reunion titre="Probabilité d'une réunion"
Pour tous les événements $A$ et $B$, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
Si $A$ et $B$ sont incompatibles, $P(A \cup B) = P(A) + P(B)$.
:::

:::demonstration de=prop-reunion
**Idée.** Découper la réunion en trois morceaux qui ne se recouvrent pas : $A$ seul, de probabilité $x$ ; $A$ et $B$, de probabilité $y$ ; $B$ seul, de probabilité $z$. Alors $P(A \cup B) = x + y + z$. Comme $P(A) = x + y$ et $P(B) = y + z$, on a $P(A) + P(B) = x + 2y + z$ : le morceau commun est compté deux fois. On le retire une fois, et il reste $x + y + z$.
:::

:::exemple titre="Dividendes et rachats d'actions"
Sur $150$ sociétés, $84$ versent un dividende, $60$ rachètent leurs propres actions, et $36$ font les deux. On tire une société au hasard. Quelle est la probabilité qu'elle ne fasse ni l'un ni l'autre ?

--- solution ---

1. Au moins l'un des deux : $84 + 60 - 36 = 108$ sociétés.
2. Ni l'un ni l'autre, le contraire : $150 - 108 = 42$ sociétés.
3. Probabilité : $\dfrac{42}{150} = 0{,}28$, soit $28\ \%$.
:::

Il arrive qu'on connaisse $P(A)$ et $P(B)$, mais pas $P(A \cap B)$. C'est même le cas habituel en finance : on sait à peu près à quelle fréquence chaque titre baisse, beaucoup moins à quelle fréquence ils baissent ensemble. On ne peut pas calculer, mais on peut **encadrer**.

:::propriete id=prop-bornes titre="Encadrer une intersection"
Pour tous les événements $A$ et $B$, $P(A \cap B)$ est au plus égal au plus petit des deux nombres $P(A)$ et $P(B)$, et :
$$P(A \cap B) \geq P(A) + P(B) - 1.$$
Quand $P(A) + P(B) - 1$ est négatif, on retient seulement $P(A \cap B) \geq 0$.
:::

:::demonstration de=prop-bornes
**Idée.** Pour la borne haute, comparer « $A$ et $B$ » à $A$ seul ; pour la borne basse, utiliser que la réunion ne dépasse pas $1$. Chaque issue de $A \cap B$ est dans $A$, donc $P(A \cap B) \leq P(A)$, et de même pour $B$. Ensuite, $P(A \cap B) = P(A) + P(B) - P(A \cup B)$, et $P(A \cup B) \leq 1$, donc $P(A \cap B) \geq P(A) + P(B) - 1$.
:::

Revenons aux deux actions du début : A monte avec une probabilité de $60\ \%$, B avec $70\ \%$. La probabilité que les deux montent est comprise entre $60 + 70 - 100 = 30\ \%$ et $60\ \%$. Pour en dire plus, il faut connaître leur lien. Multiplier $0{,}6$ par $0{,}7$ suppose que les deux actions s'ignorent, ce qui est rarement vrai : elles réagissent aux mêmes nouvelles.

Pour trois événements ou plus, on raisonne sur ce qui **manque**. Si trois événements ont pour probabilités $80$, $70$ et $60\ \%$, les échecs pèsent ensemble au plus $20 + 30 + 40 = 90\ \%$, et les trois arrivent ensemble au moins $10\ \%$ du temps.

:::point id=P4 type=nombre reponse="0.2" forme=probabilite
On sait que $P(A) = 0{,}55$, $P(B) = 0{,}4$ et $P(A \cup B) = 0{,}75$. Que vaut $P(A \cap B)$ ?
:::

## Comme en entretien {#S5}

Les questions d'entretien sur ce chapitre demandent peu de calcul, mais une idée claire. Trois réflexes suffisent presque toujours.

**Compter ce qui manque.** « Tous », « les trois », « à chaque fois » : regarde plutôt ce qui peut échouer, et additionne les échecs dans le pire des cas.

**Donner un nom à chaque issue.** Avec trois dés, un total de $9$ et un total de $10$ s'écrivent tous les deux de six façons. Pourtant $10$ sort plus souvent : $27$ issues sur $216$, contre $25$. Une écriture comme $1 + 3 + 6$ vaut six issues, $2 + 2 + 6$ en vaut trois, et $3 + 3 + 3$ une seule.

**Chercher l'inclusion.** « L'indice baisse et les taux montent » ne peut pas être plus probable que « l'indice baisse », même si l'histoire paraît plus convaincante : chaque détail ajouté retire des cas.

:::exemple titre="Trois cotes, trois sites"
Un match a trois issues. En prenant la meilleure cote chez plusieurs sites, tu trouves $2{,}20$, $3{,}60$ et $4{,}50$. Peut-on gagner à coup sûr ?

--- solution ---

1. Pour toucher $1$ € si la première issue arrive, il faut miser $\dfrac{1}{2{,}20} \approx 0{,}4545$ €. De même pour les deux autres : $0{,}2778$ € et $0{,}2222$ €.
2. Total misé : environ $0{,}9545$ €, pour toucher $1$ € quoi qu'il arrive.
3. Gain : $\dfrac{1}{0{,}9545} - 1 \approx 4{,}8\ \%$. C'est un **arbitrage**. En pratique, les mises sont plafonnées, il y a des frais, et les cotes bougent avant la dernière mise : le gain disparaît le plus souvent.
:::

:::resume
- Une issue est un résultat, l'univers $\Omega$ la liste de tous les résultats, un événement une partie de cette liste.
- « Et » : $A \cap B$. « Ou », y compris les deux : $A \cup B$. Contraire : $\overline{A}$.
- Le total vaut $1$, donc $P(\overline{A}) = 1 - P(A)$.
- Une cote décimale $c$ cache une probabilité implicite de $\dfrac{1}{c}$ ; ce qui dépasse $100\ \%$ est la marge.
- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ : on retire ce qui est compté deux fois.
- Sans connaître le lien : $P(A) + P(B) - 1 \leq P(A \cap B)$, et $P(A \cap B)$ ne dépasse aucun des deux.
:::

:::references
- [mit-18-05] couvre : univers, événements, réunion et complémentaire.
- [mit-6-041] couvre : règles de calcul sur les probabilités et encadrements.
- [bertsekas-tsitsiklis] couvre : modèles probabilistes sur un univers fini, avec exercices.
- [jane-street-guide] couvre : questions de probabilités posées à voix haute, cotes et raisonnement rapide.
:::
