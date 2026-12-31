## Huit cartes sur la table {#S1}

:::presentation
Huit cartes de calcul ne vont presque jamais huit fois plus vite qu'une. Une part du travail ne se partage pas, et les cartes doivent se parler. Tu apprends à chiffrer ces deux pertes, puis à choisir ce que l'on coupe : les exemples, les matrices ou la suite des couches. Les nombres de ce chapitre sont inventés.
:::

:::objectifs
- Calculer une accélération et son plafond.
- Chiffrer l'échange des gradients entre des copies.
- Comparer trois façons de découper un modèle.
- Calculer le temps mort d'une chaîne.
:::

## La part qui ne se partage pas {#S2}

:::definition id=def-accel titre="Accélération"
L'accélération avec $n$ cartes est la durée sur une carte, divisée par la durée sur $n$ cartes. L'efficacité est l'accélération divisée par $n$ : elle vaut 1 quand rien n'est perdu.
:::

:::propriete id=prop-plafond titre="Loi d'Amdahl"
Pour un calcul de taille fixe, si une part $s$ ne se partage pas et si le reste se partage sans aucune perte, l'accélération vaut $\frac{1}{s + (1 - s)/n}$. Pour $0 < s < 1$, elle reste sous $1/s$.
:::

:::demonstration de=prop-plafond
Prends 1 pour la durée sur une carte. Sur $n$ cartes, la part $s$ reste entière et la part $1 - s$ est divisée par $n$ : la durée vaut $s + (1 - s)/n$. Comme $(1 - s)/n$ est positif, cette durée dépasse $s$. Son inverse est donc plus petit que $1/s$.
:::

:::attention
Ce plafond suppose un travail de taille fixe. Prends 10 h fixes et 90 h de calcul par jeu de données. Huit cartes traitent huit jeux en 100 h. Une carte seule mettrait $10 + 720 = 730$ h. L'accélération vaut 7,3, alors qu'elle serait d'environ 4,7 sur un seul jeu.
:::

:::point id=P1 type=nombre reponse="20" unite="h"
Un calcul dure 60 h sur une carte, dont 10 h qui ne se partagent pas. Combien d'heures dure-t-il sur 5 cartes ?
:::

## Partager les exemples {#S3}

Chaque carte garde une copie entière du modèle et reçoit ses propres exemples. Une fois par pas, les cartes font la moyenne de leurs gradients, puis corrigent leur copie de la même façon.

:::propriete id=prop-moyenne titre="Le même gradient que le grand lot"
Si la perte est une moyenne sur les exemples, le gradient du grand lot est la moyenne des gradients des paquets, chacun compté selon son nombre d'exemples.
:::

:::demonstration de=prop-moyenne
Soit $g_i$ le gradient moyen du paquet $i$, qui contient $m_i$ exemples. Le total des gradients de ce paquet vaut $m_i\,g_i$. Le total de tous les exemples est la somme des $m_i\,g_i$. On divise par le nombre total d'exemples, la somme des $m_i$ : c'est le gradient du grand lot. Si tous les paquets ont la même taille, il reste la moyenne simple des $g_i$.
:::

:::methode titre="Chiffrer l'échange en anneau"
1. Calcule la taille $G$ du gradient : nombre de poids fois octets par poids.
2. Avec $n$ cartes, le gradient est coupé en $n$ morceaux. Il faut $n - 1$ tours pour additionner et $n - 1$ pour distribuer.
3. Chaque carte envoie donc $2G(n - 1)/n$, soit presque $2G$ quand $n$ est grand.
4. Divise par le débit du lien.
:::

:::attention
Lire huit fois plus d'exemples par seconde ne veut pas dire finir huit fois plus tôt. Si le nombre de pas passe de 10 000 à 4 000, à durée de pas égale, on finit 2,5 fois plus tôt.
:::

:::point id=P2 type=nombre reponse="0.5" unite="s"
Un gradient pèse 20 Go. Chaque carte en envoie deux fois la taille, à 80 Go/s. Combien de secondes dure l'échange ?
:::

## Couper chaque matrice {#S4}

:::definition id=def-matrices titre="Parallélisme de tenseurs"
Un tenseur est un tableau de nombres, par exemple une matrice. Chaque carte garde un morceau de chaque matrice. L'entrée étant écrite en ligne, un découpage par colonnes donne à chaque carte une partie des sorties, que l'on colle. Un découpage par lignes donne à chaque carte une partie de chaque somme : on additionne.
:::

Les poids par carte sont divisés par le nombre de cartes. En échange, il faut se parler à chaque couche, à l'aller comme au retour. Ce découpage demande donc des liens rapides.

:::exemple titre="Par lignes, à la main"
Entrée $(1 ; 3)$. Lignes de la matrice : $(2 ; 5)$ et $(4 ; 1)$. Chaque carte garde une ligne. Quelle est la sortie ?

--- solution ---

La première carte trouve $1 \times (2 ; 5) = (2 ; 5)$. La deuxième trouve $3 \times (4 ; 1) = (12 ; 3)$. On additionne : $(14 ; 8)$. Chaque carte avait un bout de chaque sortie, et aucune n'avait une sortie complète.
:::

:::point id=P3 type=nombre reponse="12" unite="Go"
Un modèle a 48 milliards de poids, à 2 octets chacun. On coupe chaque matrice entre 8 cartes. Combien de Go de poids par carte ?
:::

## Couper la suite des couches {#S5}

:::definition id=def-chaine titre="Parallélisme de pipeline"
Pipeline veut dire ici « chaîne de travail ». La première carte garde les premières couches, la deuxième les suivantes, et ainsi de suite. Le lot est coupé en petits lots, qui passent l'un derrière l'autre.
:::

:::propriete id=prop-chaine titre="Durée d'un aller dans la chaîne"
Avec $k$ cartes de même vitesse et $m$ petits lots, si les transferts entre cartes sont négligés, l'aller seul prend $k + m - 1$ étapes. Chaque carte travaille une part $\frac{m}{m + k - 1}$ de ce temps.
:::

:::demonstration de=prop-chaine
Le premier petit lot traverse $k$ cartes : il sort après $k$ étapes. Les autres le suivent à une étape d'écart, et il en reste $m - 1$. Le total est $k + m - 1$. Chaque carte traite $m$ petits lots, donc travaille $m$ étapes sur ce total.
:::

:::attention
Un pas d'entraînement comprend aussi le retour de l'erreur, qui traverse la chaîne en sens inverse. S'il commence après tout l'aller et si ses étapes durent autant, il faut $2(k + m - 1)$ étapes. Chaque carte en travaille $2m$ : la part utile reste $\frac{m}{m + k - 1}$.
:::

Voici les trois découpages sur un même calcul inventé de 800 ms. Pour les exemples, l'échange coûte 40 ms par pas. Pour les matrices, 80 échanges de 1 ms. Pour la chaîne, 16 petits lots, sans compter les échanges aux frontières.

:::python
```python
calcul, m = 800, 16
print('cartes  exemples  matrices  chaîne')
for n in (1, 2, 4, 8, 16, 32):
    echange = 1 if n > 1 else 0
    exemples = calcul / n + 40 * echange
    matrices = calcul / n + 80 * echange
    chaine = calcul / (n * m) * (m + n - 1)
    print(f'{n:6d}  {exemples:8.0f}  {matrices:8.0f}  {chaine:6.0f}')
```
:::

À 8 cartes, un pas dure 140 ms en partageant les exemples, 180 ms en coupant les matrices et environ 144 ms à la chaîne. À 32 cartes : 65, 105 et environ 73 ms. Aucun des trois ne va 32 fois plus vite.

Chacun a son plancher : 40 ms d'échange, 80 ms d'échange, ou 50 ms pour la chaîne, car le temps mort grandit avec le nombre de cartes. Ce classement dépend des nombres choisis. Et si le modèle ne tient pas sur une carte, la première colonne n'est plus possible.

:::point id=P4 type=nombre reponse="15" unite="s"
5 cartes à la chaîne, 11 petits lots, 1 s par carte et par petit lot. À l'aller, sans compter les transferts, au bout de combien de secondes le dernier sort-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nous avons 64 cartes, que faites-vous ? »"
Huit machines de huit cartes. Le réseau entre les machines est lent. Le modèle ne tient pas sur une carte, mais il tient sur huit.

--- solution ---

« Je regarde d'abord la mémoire : il faut huit cartes pour porter le modèle. Je coupe donc les matrices dans chaque machine, là où les liens sont rapides. Ensuite, je partage les exemples entre les huit machines, avec une moyenne des gradients par pas. Je chronomètre le calcul, les deux sortes d'échange et la part fixe. Puis je compare le temps pour atteindre la même qualité, et pas seulement le nombre d'exemples lus par seconde. »

En deux phrases : « La mémoire me dit s'il faut couper le modèle, le réseau me dit où. Et je juge le résultat au temps pour atteindre la même qualité. »
:::

## Récapitulatif {#S7}

:::resume
- À travail fixe, l'accélération reste sous $1/s$.
- Partager les exemples : une copie par carte, un échange de gradients par pas.
- Couper les matrices : moins de mémoire par carte, un échange à chaque couche.
- Couper les couches : peu d'échanges, mais des temps morts.
- Le bon juge est le temps pour atteindre la même qualité.
:::

:::references
- [arxiv-attention] couvre : l'architecture dont on coupe ici les matrices et les couches. En anglais.
- [arxiv-int8] couvre : passer la plupart des dimensions à 8 bits, pour réduire la mémoire avant de couper. En anglais.
:::
