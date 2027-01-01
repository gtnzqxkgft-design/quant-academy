## La table réservée {#S1}

:::presentation
Quand une pièce risque de manquer, on peut acheter une place dans l'usine avant d'acheter la pièce. On peut même payer pour que l'usine existe. Ce chapitre chiffre une réservation, choisit combien de places prendre, et prévoit le jour où le fournisseur tombe. Les exemples sont fictifs, sauf les faits dont la source est donnée.
:::

:::objectifs
- Calculer le coût d'une réservation de capacité.
- Savoir ce qu'une avance donne, et ce qu'elle engage.
- Trouver combien de places réserver.
- Limiter la perte si le fournisseur fait faillite.
:::

## Réserver une place {#S2}

:::definition id=def-reservation titre="Réservation de capacité"
Tu paies $f$ par place, d'avance, que tu l'utilises ou non. Ensuite, chaque pièce prise coûte $w$. Au-delà des places réservées, tu achètes au prix du marché $s$. C'est un **droit** d'acheter, pas une obligation.
:::

:::methode titre="Lire une offre de réservation"
1. Noter les trois prix : la place, la pièce réservée, la pièce au marché un jour de pénurie.
2. Calculer le coût d'un mois calme et celui d'un mois tendu.
3. Calculer le coût d'un mois sans aucun besoin.
4. Comparer chaque mois avec le marché seul.
:::

:::exemple titre="Six cents pièces sur mille places"
Mille places à 3 €, et 600 pièces prises à 10 €. Au marché, la pièce coûte 18 €. Fallait-il réserver ?

--- solution ---

Réservation : $1\,000 \times 3 + 600 \times 10 = 9\,000$ €. Marché : $600 \times 18 = 10\,800$ €. Ce mois-là, oui. Si le marché était resté à 12 €, la réponse serait non.
:::

:::attention
En 2000, HP manque de mémoire pour ses imprimantes. L'entreprise a ensuite combiné des achats fermes, des achats au choix et des achats au marché. On s'engage fermement sur ce dont on est sûr, et on réserve le reste.
:::

:::point id=P1 type=nombre unite="€" reponse="6100"
Tu réserves 800 places à 2 €. Tu prends 500 pièces à 9 €. Combien paies-tu en tout ?
:::

## Payer d'avance {#S3}

:::definition id=def-avance titre="L'avance"
Tu verses une somme avant la livraison. Le fournisseur s'en sert pour acheter des machines ou des matières. Il te la rend en remises, pièce après pièce. Tu obtiens une place et souvent un meilleur prix, et tu prends un **risque** : celui qu'il ne livre pas.
:::

:::exemple titre="Un milliard deux cent cinquante millions"
Le 21 novembre 2005, Apple annonce des accords avec cinq fabricants de mémoire, jusqu'en 2010, et prévoit de verser 1,25 milliard de dollars d'avance en trois mois. Que lui apporte cet argent ?

--- solution ---

Des pièces garanties pendant des années, dans un marché où beaucoup d'entreprises en cherchent. Avec cinq fabricants, elle ne dépend pas d'une seule usine. Le risque : si ses ventes s'étaient effondrées, l'argent était déjà parti.
:::

:::attention
Une avance n'est pas gratuite. Si ton entreprise emprunte à 5 %, une remise de 3 % pour payer un an plus tôt te fait perdre de l'argent, sauf si tu achètes aussi une place.
:::

:::point id=P2 type=nombre unite="pièces" reponse="18000"
Tu avances 90 000 €. Le fournisseur te rend 5 € par pièce achetée. Combien de pièces faut-il acheter pour tout récupérer ?
:::

## Combien réserver {#S4}

:::definition id=def-seuil titre="Le seuil d'utilisation"
Quand une place sert, elle fait économiser $s - w$. Elle coûte $f$ dans tous les cas. Elle vaut son prix si elle sert dans une proportion d'au moins $\frac{f}{s - w}$ des cas.
:::

:::propriete id=prop-places titre="Le nombre de places"
Il faut réserver jusqu'à couvrir une proportion $1 - \frac{f}{s - w}$ des cas.
:::

:::demonstration de=prop-places
La $q$-ième place sert quand le besoin atteint $q$. Son gain moyen est $(s - w)$ multiplié par la probabilité que le besoin atteigne $q$, et son coût est $f$. Cette probabilité baisse quand $q$ augmente. On s'arrête quand elle vaut $\frac{f}{s - w}$. Le besoin est alors inférieur à $q$ dans une proportion $1 - \frac{f}{s - w}$ des cas.
:::

:::python
```python
f, w, s, m = 3, 10, 18, 1000
print('reserve cout moyen')
for q in (0, 250, 500, 625, 750, 1000):
    pris = q - q*q/(2*m)
    reste = m/2 - pris
    print(q, round(f*q + w*pris + s*reste))
```
```sortie
reserve cout moyen
0 9000
250 8000
500 7500
625 7438
750 7500
1000 8000
```
:::

:::attention
Le creux est large : entre 500 et 750 places, le coût moyen change très peu. Il vaut mieux une réponse à peu près juste, négociée à temps, qu'une réponse exacte trop tard.
:::

:::point id=P3 type=nombre unite="%" reponse="80"
Une place coûte 2 €. La pièce coûte 10 € réservée, et 20 € au marché. Quel pourcentage des cas faut-il couvrir ?
:::

## Si le fournisseur tombe {#S5}

:::definition id=def-garantie titre="Garantie et versements"
Une **garantie** (ou sûreté) donne un droit sur un bien précis, une machine par exemple, si le fournisseur ne peut plus payer. Des **versements par étapes** limitent la somme déjà partie. Perte s'il tombe : somme versée moins garantie.
:::

:::exemple titre="Le saphir et la quatrième porte"
En 2013, Apple accepte d'avancer 578 millions de dollars à GT Advanced Technologies, en quatre versements liés à des étapes de qualité et de quantité. Que s'est-il passé ?

--- solution ---

L'entreprise dit avoir reçu 439 millions. Le dernier versement n'a pas été fait, et elle s'est placée en faillite le 6 octobre 2014. Un accord approuvé en décembre a prévu un remboursement sur quatre ans. Les deux côtés n'ont pas raconté la même histoire, et un chapitre ne peut pas les départager. Il peut retenir les étapes et l'accord de remboursement.
:::

:::attention
Une avance peut aussi fragiliser celui qui la reçoit : il grandit vite, pour un seul client. S'il tombe, tu perds l'argent **et** les pièces.
:::

:::point id=P4 type=nombre unite="€" reponse="180000"
Tu as versé 300 000 € à un fournisseur. Ta garantie vaut 120 000 €. Combien perds-tu s'il fait faillite ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le billet dans le livre"
Mon grand-père gardait un billet de cinquante euros dans un dictionnaire, à la lettre U, comme « urgence ». Il y est resté onze ans. Quand il est mort, nous l'avons cherché. Il n'y était plus. À la place, il y avait un papier plié. Que disait-il ?

--- solution ---

« Emprunté pour le taxi, le soir où tu es né. Je le remettrai. » La date, c'était mon anniversaire. Le billet, lui, était deux pages plus loin, à « utile ». Il l'avait remis. Il s'était juste trompé de mot. Ou peut-être pas.
:::

## Récapitulatif {#S7}

:::resume
Réserver, c'est payer une place pour avoir le droit d'acheter. Prends-en tant que la place suivante sert assez souvent pour son prix. Avancer de l'argent ouvre des portes et crée un risque : lis les comptes, verse par étapes, prends une garantie, et calcule ce que tu perds s'il tombe.
:::

:::references
- [apple-flash-2005] couvre : les cinq accords de 2005 et la somme avancée.
- [hp-flash-presse] couvre : la pénurie de mémoire de 2000 et les nouveaux contrats.
- [hp-prm-2008] couvre : la méthode de HP pour partager ses achats en plusieurs engagements.
- [sec-gtat-2019] couvre : les quatre versements, les étapes et la faillite.
- [gtat-8k-2015] couvre : la somme reçue et l'accord approuvé en décembre 2014.
:::
