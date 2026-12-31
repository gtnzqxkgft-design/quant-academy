## Trop de coins {#S1}

:::presentation
Avec deux produits, on dessine et l'on essaie les coins. Avec cent, il y en a trop. Ce chapitre explique la méthode du simplexe : décrire un coin sans dessin, passer au suivant en montant, prouver que l'on est arrivé. Puis il confie le calcul à un programme, et apprend à relire sa réponse. L'exemple de la camionnette est fictif.
:::

:::objectifs
- Décrire un coin avec des écarts.
- Faire un pas du simplexe à la main.
- Prouver qu'un coin est le meilleur.
- Écrire un modèle pour un programme, et contrôler sa réponse.
:::

## Ce qu'est un coin {#S2}

La camionnette de ce chapitre charge $a$ caisses A à 50 € et $b$ caisses B à 40 €.

$$2a + b \le 12 \quad \text{(poids)} \qquad a + 2b \le 12 \quad \text{(volume)} \qquad a + b \le 7 \quad \text{(places)}$$

:::definition id=def-ecart titre="Écart"
L'**écart** d'une limite « utilisé $\le$ disponible » est ce qui reste : disponible moins utilisé. Il est nul quand la limite est atteinte, et négatif quand le plan est interdit. En ajoutant un écart à chaque limite, on la transforme en égalité : $2a + b + e_1 = 12$, avec $e_1 \ge 0$.
:::

:::propriete id=prop-coin-zeros titre="Un coin, ce sont des zéros"
Avec $n$ quantités et $m$ limites, un coin du domaine a au moins $n$ nombres nuls parmi les $n + m$ quantités et écarts. Il a donc **au plus $m$ nombres non nuls**.
:::

Au coin $(5 ; 2)$, par exemple : $a = 5$, $b = 2$, écarts 0, 3 et 0. Trois limites, trois nombres non nuls.

:::attention
Un croisement de deux lignes n'est un coin que s'il respecte **toutes** les limites. Poids et volume sont pleins ensemble en $(4 ; 4)$ : cela fait huit caisses, pour sept places.
:::

:::point id=P1 type=nombre reponse="2"
On charge 4 A et 2 B. La limite de poids est $2a + b \le 12$. Quel est son écart ?
:::

## Passer au coin suivant {#S3}

:::definition id=def-gain-reel titre="Gain réel"
À un coin, le **gain réel** d'une quantité est ce que gagne l'objectif quand on l'augmente d'une unité, une fois retiré ce qu'il faut céder pour rester possible. On l'appelle aussi **coût réduit**.
:::

:::methode titre="Un pas du simplexe"
1. Choisis une quantité dont le gain réel est positif.
2. Pour chaque limite dont on s'approche, divise l'écart par la vitesse d'approche.
3. Avance du plus petit de ces nombres. Une nouvelle limite est atteinte : c'est le coin suivant.
4. Recommence. S'il n'y a plus de gain réel positif, arrête-toi.
:::

:::exemple titre="De zéro à 330 €"
Suivre la méthode pour la camionnette.

--- solution ---

1. En $(0 ; 0)$, une A rapporte 50 €. Poids : $12 \div 2 = 6$. Volume : 12. Places : 7. On avance de 6. Coin $(6 ; 0)$, 300 €.
2. Le poids est plein. Une B de plus demande de céder une demi-A : $40 - 25 = 15$ €. Le volume laisse avancer de 4, les places de 2. On avance de 2. Coin $(5 ; 2)$, 330 €.
3. Poids et places sont pleins. Libérer une unité de poids en gardant les places, c'est échanger une A contre une B : $-10$ €. Libérer une place en gardant le poids, c'est revenir en arrière : $-30$ €. Rien ne monte. C'est fini.
:::

:::point id=P2 type=nombre reponse="5" unite="pièces"
Une pièce prend 3 h de machine et 2 h de finition. Il reste 24 h de machine et 10 h de finition. Combien de pièces au plus ?
:::

## Savoir s'arrêter {#S4}

:::propriete id=prop-voisins titre="Les voisins suffisent"
Dans un programme linéaire, un coin dont aucune arête ne monte est le meilleur plan de tout le domaine.
:::

:::demonstration de=prop-voisins
Soit $P$ ce coin. Supposons qu'un plan possible $Q$ rapporte plus. Le segment de $P$ à $Q$ est dans le domaine, car chaque limite est linéaire : si elle est respectée aux deux bouts, elle l'est au milieu. Le gain est linéaire aussi, donc il monte dès le premier pas vers $Q$. Or toute direction qui part de $P$ dans le domaine est une combinaison, avec des coefficients positifs, des arêtes qui partent de $P$. Si aucune arête ne monte, cette combinaison ne monte pas non plus. Contradiction.
:::

:::propriete id=prop-issues titre="Quatre issues, pas une de plus"
Un programme linéaire a soit un seul meilleur coin, soit tout un bord ou une facette de plans aussi bons, soit aucun plan possible, soit un objectif sans limite.
:::

:::attention
Un coin où plus de limites que nécessaire se touchent est **dégénéré**. La méthode peut y faire un pas qui ne change rien. Dans des exemples construits exprès, le simplexe peut aussi visiter un très grand nombre de coins. En pratique, il en visite peu. D'autres méthodes, depuis 1984, traversent l'intérieur du domaine.
:::

:::point id=P3 type=nombre reponse="350" unite="€"
Deux coins voisins rapportent tous les deux 350 €. Combien rapporte le plan situé au milieu du bord qui les relie ?
:::

## Confier le calcul {#S5}

La fonction `linprog`, de la bibliothèque SciPy, **minimise** un coût, avec des limites écrites « $\le$ » et des quantités positives par défaut. Sur ton ordinateur, la camionnette s'écrit ainsi :

```
from scipy.optimize import linprog

r = linprog([-50, -40],
            A_ub=[[2, 1], [1, 2], [1, 1]],
            b_ub=[12, 12, 7])
print(r.status, r.x, r.fun, r.slack)
```

La réponse : code 0, plan 5 et 2, objectif −330, écarts 0, 3 et 0.

:::definition id=def-code titre="Code de réponse"
Avec `linprog`, **0** veut dire « résolu », **2** « contradictoire », **3** « sans limite ». On lit ce code avant le plan.
:::

:::python
```python
def verifier(x, A, h):
    for ligne, dispo in zip(A, h):
        utilise = sum(p * q for p, q in zip(ligne, x))
        print(utilise, "sur", dispo)

A = [[2, 1], [1, 2], [1, 1]]
verifier([5, 2], A, [12, 12, 7])
print(50 * 5 + 40 * 2)
```
```sortie
12 sur 12
9 sur 12
7 sur 7
330
```
:::

:::methode titre="Relire une réponse"
1. Lis le code.
2. Remets le plan dans chaque limite.
3. Recalcule l'objectif, avec le bon signe.
4. Essaie un échange à la main : il ne doit rien gagner.
:::

:::point id=P4 type=nombre reponse="330" unite="€"
Tu veux la plus grande marge, avec un programme qui minimise. Tu lui donnes les marges avec un signe moins. Il répond −330. Quelle est la marge ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le plan a tout changé »"
On te dit : « Hier, il fallait livrer depuis le nord. Ce matin, un tarif a bougé d'un euro, et il faut tout livrer depuis le sud. Pourquoi ? »

--- solution ---

« Le meilleur plan est un coin. Quand un tarif bouge un peu, il reste le même. À un tarif précis, deux coins sont à égalité, puis le meilleur saute à l'autre. Au moment du saut, les deux plans coûtent presque pareil. Si changer vous coûte de l'énergie, gardons celui d'hier : je peux vous dire combien d'euros cela représente. »
:::

## Récapitulatif {#S7}

:::resume
- Écart : ce qui reste avant la limite.
- Un pas : avancer jusqu'à la première limite.
- Aucun voisin meilleur : c'est le sommet.
- « Sans limite » : une contrainte oubliée.
- Le programme minimise : change le signe.
- Lis le code, puis revérifie le plan.
:::

:::references
- [mit-15-053] couvre : la géométrie et la méthode du simplexe, séances 3 à 5.
- [dantzig-regime] couvre : le premier grand calcul fait à la main.
- [doc-scipy-linprog] couvre : la fonction linprog.
- [acm-karmarkar] couvre : la méthode qui traverse l'intérieur.
:::
