## Trois fois la même erreur {#S1}

:::mission ref=K01 kp=INFO-107.C3:fille retour=S6 titre="Quarante lignes recopiées"
Une correction à faire, trois classes.
--- apres ---
Ce qui est commun s'écrit une seule fois, dans une classe **mère**. Les autres classes en partent.
:::

:::predire ref=K02 kp=INFO-107.C3:fille titre="Le chat et l'animal"
Une classe vide, ou presque.
--- apres ---
La fille reçoit toutes les méthodes de sa mère, et ajoute les siennes.
:::

## Une classe qui part d'une autre {#S2}

:::classer ref=K03 kp=INFO-107.C3:fille titre="Est un, ou pas ?"
Essaie la phrase à voix haute.
:::

:::carte ref=K04 kp=INFO-107.C3:fille lire=def-heritage titre="Une option est un titre"
Une seule ligne à écrire.
:::

:::carte ref=K05 kp=INFO-107.C3:fille titre="La mère d'abord"
Six lignes en désordre.
:::

:::piege ref=K06 kp=INFO-107.C3:fille confiance=oui titre="Une option, un titre ?"
On interroge l'objet sur sa classe.
--- apres ---
`isinstance` accepte aussi les filles. C'est presque toujours ce que tu veux.
:::

:::recap refs=P1,K07/1 kp=INFO-107.C3:fille titre="Compter les méthodes"
:::

## Quelle méthode est appelée ? {#S3}

:::predire ref=K08 kp=INFO-107.C3:redefinir titre="Des frais différents"
Une boucle, deux objets.
--- apres ---
La fille peut **réécrire** une méthode. Sa version passe avant celle de la mère.
:::

:::carte ref=K09 kp=INFO-107.C3:redefinir lire=def-recherche figure=recherche titre="Où Python cherche"
Du plus proche au plus lointain.
:::

:::estompe ref=K10 kp=INFO-107.C3:redefinir montrer=2 titre="Le call et le put"
**L'idée** : une seule boucle, et chaque produit sait ce qu'il paie.
--- etape but="La mère" ---
Elle range `k`, commun aux deux produits.
--- etape but="Le call" ---
Il paie quand le prix dépasse `k`.
--- etape but="Le put" ---
Il paie dans le cas contraire.
:::

:::piege ref=K11 kp=INFO-107.C3:redefinir confiance=oui titre="Une méthode de la mère, un objet de la fille"
`bilan` est dans la mère, `frais` dans la fille.
--- apres ---
`self` reste l'option, même dans une méthode écrite par la mère.
:::

:::classer ref=K12 kp=INFO-107.C3:redefinir titre="Trois générations"
Qui répond ?
:::

:::carte ref=K13 kp=INFO-107.C3:redefinir titre="Une lettre de travers"
Le programme tourne, le résultat est faux.
:::

:::recap refs=P2,K31/1 kp=INFO-107.C3:redefinir titre="La bonne version"
:::

## Appeler la classe mère {#S4}

:::predire ref=K14 kp=INFO-107.C3:parent titre="Un peu plus que la mère"
Un calcul, puis cinq de plus.
--- apres ---
`super()` donne accès à la version de la mère, sans la recopier.
:::

:::estompe ref=K15 kp=INFO-107.C3:parent montrer=2 titre="Un titre avec un coupon"
**L'idée** : laisser la mère ranger ce qu'elle connaît, et ranger le reste.
--- etape but="La mère" ---
Elle range le prix.
--- etape but="La fille" ---
Elle reçoit une valeur de plus : le coupon.
--- etape but="Le constructeur" ---
Appeler celui de la mère, puis ranger le coupon.
:::

:::piege ref=K16 kp=INFO-107.C3:parent confiance=oui titre="Le constructeur oublié"
Une ligne manque, et rien ne le dit.
--- apres ---
Si la fille écrit `__init__`, c'est à elle d'appeler celui de la mère.
:::

:::exemple ref=K29/1 kp=INFO-107.C3:parent pourquoi_apres=1 titre="Deux constructeurs, un objet"
La mère range 3 attributs, la fille 2.
--- etape but="La mère" ---
`super().__init__(…)` range 3 attributs dans l'objet.
--- etape but="La fille" ---
Elle en range 2 dans le **même** objet : 5 en tout.
:::

:::classer ref=K17 kp=INFO-107.C3:parent titre="Garder, compléter, remplacer"
Trois situations.
:::

:::recap refs=P3,K18/1 kp=INFO-107.C3:parent titre="Remonter, puis redescendre"
:::

## Être ou avoir {#S5}

:::carte ref=K19 kp=INFO-107.C3:avoir lire=def-composition titre="Un drôle de portefeuille"
Une classe fille mal choisie.
:::

:::classer ref=K20 kp=INFO-107.C3:avoir titre="« Est un », « a un »"
Trois couples.
:::

:::carte ref=K21 kp=INFO-107.C3:avoir titre="Le fonds et ses lignes"
Des objets dans un objet.
:::

:::piege ref=K22 kp=INFO-107.C3:avoir confiance=oui titre="Le manchot"
Un oiseau qui ne vole pas.
--- apres ---
Une fille doit pouvoir remplacer sa mère partout, sans surprise.
:::

:::recap refs=P4,K24/1 kp=INFO-107.C3:avoir titre="Ce que vaut le fonds"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=INFO-107.C3:avoir titre="Un simulateur, trois stratégies"
Que faut-il écrire trois fois ?
:::

:::carte ref=K25 kp=INFO-107.C3:avoir titre="Suivre la tendance"
Le simulateur demande, la stratégie répond.
:::

:::carte ref=K26 kp=INFO-107.C3:redefinir titre="Un oubli qui s'entend"
La mère ne connaît pas la réponse.
:::

:::carte ref=K27 kp=INFO-107.C3:parent titre="Une erreur à toi"
Une classe d'une ligne.
:::

:::recap refs=K28,K30/1 kp=INFO-107.C3:avoir titre="Avant de continuer"
:::
