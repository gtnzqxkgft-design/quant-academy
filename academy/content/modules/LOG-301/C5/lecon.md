## 0,4 dépôt {#S1}

:::presentation
Ouvrir ou non un dépôt, lancer ou non un projet : ces choix ne se coupent pas. Ce chapitre les écrit avec des variables qui valent 0 ou 1, montre pourquoi on ne peut pas tout essayer, puis explique comment jeter des millions de plans sans les regarder. Les projets, les loyers et les tarifs sont des exemples fictifs.
:::

:::objectifs
- Écrire une décision, un coût fixe et une règle avec des 0 et des 1.
- Obtenir une borne en relâchant le problème.
- Couper des branches grâce à une borne.
- Choisir une écriture serrée.
:::

## Oui ou non, en nombres {#S2}

:::definition id=def-binaire titre="Variable binaire"
Une **variable binaire** vaut 0 ou 1 : non ou oui. Un programme linéaire dont certaines variables doivent être entières s'appelle un **programme en nombres entiers**.
:::

| Ce que l'on veut dire | Ce que l'on écrit |
|---|---|
| Si Sud est ouvert, Nord aussi | $y_S \le y_N$ |
| L'un ou l'autre, pas les deux | $y_S + y_N \le 1$ |
| Au moins deux dépôts sur trois | $y_N + y_C + y_S \ge 2$ |
| Rien ne part d'un dépôt fermé | $q \le M\,y$ |
| Zéro, ou au moins 10 | $q \ge 10\,y$ et $q \le M\,y$ |

:::exemple titre="Trois dépôts possibles"
Loyers par jour : Nord 120 €, Centre 100 €, Sud 130 €. Quatre magasins à livrer. Quels dépôts ouvrir ?

| Tarif (€) | Île (20) | Val (15) | Baie (10) | Cap (15) |
|---|---|---|---|---|
| Nord | 2 | 6 | 9 | 7 |
| Centre | 7 | 3 | 4 | 8 |
| Sud | 8 | 7 | 3 | 2 |

--- solution ---

Il y a sept cas, si l'on ouvre au moins un dépôt. Chaque magasin est servi par le moins cher des dépôts ouverts.

| Ouverts | Loyers | Transport | Total |
|---|---|---|---|
| Nord et Sud | 250 | 190 | **440** |
| Nord | 120 | 325 | 445 |
| Centre | 100 | 345 | 445 |
| Nord et Centre | 220 | 230 | 450 |
| Sud | 130 | 325 | 455 |
| Centre et Sud | 230 | 245 | 475 |
| Les trois | 350 | 145 | 495 |

Le dépôt au loyer le plus bas, Centre, n'est pas dans le meilleur plan.
:::

:::point id=P1 type=nombre reponse="240" unite="€"
Un dépôt coûte 120 € de loyer par jour, puis 3 € par palette. On y charge 40 palettes. Quel est le coût de la journée ?
:::

## Relâcher pour borner {#S3}

Avec $n$ décisions, il y a $2^n$ combinaisons : 1 024 pour 10 dépôts, plus d'un million pour 20, plus d'un milliard pour 30.

:::definition id=def-relachement titre="Problème relâché"
Le **problème relâché** est le même problème, où chaque variable binaire peut prendre toutes les valeurs entre 0 et 1. Il se résout vite. On dit aussi **relaxation linéaire**.
:::

:::propriete id=prop-borne titre="Ce que donne le problème relâché"
Pour un gain à rendre maximal, le problème relâché donne un **plafond**. Pour un coût à rendre minimal, il donne un **plancher**. Dans les deux cas, on parle de **borne**.
:::

:::demonstration de=prop-borne
Tout plan entier possible est aussi permis dans le problème relâché, avec le même gain. Le meilleur plan relâché fait donc au moins aussi bien que le meilleur plan entier. Pour un coût, le même raisonnement donne « au plus aussi cher ».
:::

:::attention
Arrondir le plan relâché ne donne ni le meilleur plan, ni toujours un plan possible. Projets A (coût 6, gain 57), B (5, 50) et C (5, 45), budget 10 : le plan relâché prend B et 0,83 de A. A et B coûtent 11. Le meilleur choix est B et C.
:::

:::python
```python
def meilleur(g, c, b):
    cas = [(0, 0)]
    for i in range(len(g)):
        cas = cas + [(u + g[i], v + c[i]) for u, v in cas]
    return max(u for u, v in cas if v <= b)

print(meilleur([57, 50, 45], [6, 5, 5], 10))
print(meilleur([57, 50, 45], [6, 5, 5], 11))
```
```sortie
95
107
```
:::

:::point id=P2 type=nombre reponse="1024"
Dix dépôts sont possibles, chacun ouvert ou fermé. Combien y a-t-il de combinaisons ?
:::

## Couper des branches {#S4}

:::propriete id=prop-coupe titre="Quand jeter une branche"
Une **branche** est l'ensemble des plans qui respectent quelques choix déjà faits. On la jette dans trois cas : elle ne contient aucun plan possible, sa borne n'est pas meilleure que notre meilleur plan, ou sa solution relâchée est entière, et on la garde alors comme plan.
:::

:::exemple titre="L'arbre des trois projets"
A (6, 57), B (5, 50), C (5, 45), budget 10.

--- solution ---

1. Tout le problème : plafond 97,5, avec 0,83 de A. On coupe sur A.
2. Sans A : B et C, gain **95**, entier. C'est notre meilleur plan.
3. Avec A : plafond 97, avec 0,8 de B. On coupe sur B.
4. Avec A et B : 11 de coût. Impossible.
5. Avec A, sans B : plafond 93, moins que 95. On jette.

Il ne reste rien à ouvrir. Le meilleur gain est 95, et c'est prouvé.
:::

:::definition id=def-ecart titre="Écart d'optimalité"
L'**écart** compare le meilleur plan trouvé et la meilleure borne. Pour un coût $z$ et une borne $b$, il vaut $(z - b) \div z$. Le vrai minimum est entre les deux. Un écart nul est une preuve.
:::

:::attention
Un écart de 2 % ne promet pas 2 % à gagner. Il dit que l'on n'est pas à plus de 2 % du meilleur.
:::

:::point id=P3 type=nombre reponse="5" unite="%"
Ton meilleur plan coûte 440 €. La borne est de 418 €. Quel est l'écart, en % du plan ?
:::

## Écrire serré {#S5}

:::propriete id=prop-serre titre="Une borne meilleure pour le même problème"
Deux écritures peuvent accepter les mêmes plans entiers, et donner des bornes différentes. Dans $q \le M\,y$, plus $M$ est petit, meilleure est la borne. $M$ doit pourtant rester au moins égal à la plus grande quantité utile.
:::

:::exemple titre="Trois dépôts, deux écritures"
Le vrai minimum est de 440 €.

--- solution ---

**Écriture lâche.** Une limite par dépôt : tout ce qui en part est au plus $60\,y$. Borne : environ 264 €. L'écart est de 40 %.

**Écriture serrée.** Une limite par route : ce qui va au magasin $j$ est au plus $d_j\,y$, où $d_j$ est ce qu'il demande. Borne : 435 €. L'écart est d'environ 1 %.

Douze limites au lieu de trois, et presque tout le travail est déjà fait.
:::

:::methode titre="Un modèle trop lent"
1. Lis la borne du problème relâché. Compare-la à un plan connu.
2. Cherche les très grands nombres, et remplace chacun par la plus petite valeur sûre.
3. Écris une limite par route, plutôt qu'une par dépôt.
4. Range les objets identiques : le camion 2 ne roule que si le camion 1 roule.
5. Donne le plan actuel au programme.
:::

:::point id=P4 type=nombre reponse="30" unite="€"
Un loyer est de 120 €. On charge 15 palettes, et la limite est $q \le 60\,y$. Quel loyer le problème relâché compte-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Combien d'entrepôts nous faut-il ? »"
On te dit : « Nous en avons sept en Europe. Est-ce le bon nombre ? »

--- solution ---

« Je n'en sais rien encore, et voici comment je le saurais. Une décision oui ou non par site, avec son loyer et son coût de fermeture. Les livraisons, avec un délai maximal par client. Je calcule d'abord ce que coûte le réseau actuel dans le modèle, pour vérifier que l'on retrouve vos factures. Puis je cherche mieux, et je vous donne trois plans voisins avec leur écart à la borne. Un modèle ne voit ni les salariés ni les clients que l'on perd en déménageant : cette partie-là se discute, elle ne se calcule pas. »
:::

## Récapitulatif {#S7}

:::resume
- 0 ou 1 : une décision.
- $q \le M\,y$ relie décision et quantité.
- $n$ décisions, $2^n$ plans.
- Relâcher donne une borne, pas un plan.
- Borne moins bonne que notre plan : on jette la branche.
- La meilleure écriture a la borne la plus proche.
:::

:::references
- [land-doig-1960] couvre : la méthode de séparation et évaluation.
- [mit-15-053] couvre : la programmation en nombres entiers, séances 10 à 13.
- [mit-15-093j] couvre : les applications discrètes, la séparation et les coupes, séances 12 et 13.
:::
