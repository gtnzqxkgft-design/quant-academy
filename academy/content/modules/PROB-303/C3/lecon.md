## Deux courbes jumelles {#S1}

:::presentation
Deux prix qui montent ensemble semblent liés. Pourtant, deux jeux de pile ou face font la même chose. Ce chapitre apprend à reconnaître une série qui erre, à le tester, et à éviter le piège le plus coûteux de l'analyse de données financières.
:::

:::objectifs
- Dire ce qu'est une racine unitaire, et ce qu'elle change.
- Conduire un test de Dickey-Fuller et lire son résultat.
- Choisir entre rien, une constante et une tendance.
- Repérer une régression fallacieuse.
- Décider s'il faut différencier.
:::

## Le coefficient qui vaut 1 {#S2}

:::definition id=def-racine titre="Racine unitaire"
Un AR(1) a une racine unitaire quand son coefficient vaut exactement 1. Chaque choc reste alors en entier dans la série. Une série qu'il faut différencier $d$ fois pour la rendre stationnaire est dite **intégrée d'ordre $d$**, notée I(d).
:::

:::propriete id=prop-g titre="Écriture en variations"
Si $x_t = c + f\,x_{t-1} + e_t$, alors $x_t - x_{t-1} = c + g\,x_{t-1} + e_t$, avec $g = f - 1$. La racine unitaire correspond à $g = 0$, et le retour à la moyenne à $g < 0$.
:::

:::demonstration de=prop-g
On retire $x_{t-1}$ des deux côtés. À droite, $f\,x_{t-1} - x_{t-1} = (f - 1)\,x_{t-1}$. Le reste ne change pas.
:::

:::point id=P1 type=nombre reponse="-0.07"
Un AR(1) a un coefficient de 0,93. Combien vaut $g$, dans l'écriture en variations ?
:::

## Le test {#S3}

:::definition id=def-df titre="Test de Dickey-Fuller"
On régresse les variations sur la valeur d'hier. Hypothèse de départ : $g = 0$, la série a une racine unitaire. La statistique vaut $g$ divisé par son erreur-type. On rejette quand elle est **plus petite** que le seuil.
:::

Sous l'hypothèse de départ, cette statistique ne suit pas une loi de Student. Dickey et Fuller ont calculé ses seuils à part. Au niveau de 5 %, et avec beaucoup de jours :

| Régression | Seuil |
|---|---|
| sans constante | −1,95 |
| avec constante | −2,86 |
| avec constante et tendance | −3,41 |

:::attention
Ne pas rejeter ne prouve pas que la série erre. Avec peu de jours, un retour lent passe inaperçu.
:::

:::point id=P2 type=nombre reponse="-3"
Le coefficient $g$ vaut −0,09 et son erreur-type 0,03. Que vaut la statistique ?
:::

## Bien régler le test {#S4}

:::definition id=def-adf titre="Test augmenté (ADF)"
On ajoute dans la régression quelques variations passées, jusqu'à ce que les restes n'aient plus de mémoire. Les seuils restent les mêmes.
:::

On met une constante si la série varie autour d'un niveau, une constante et une tendance si elle suit une pente, et rien si elle est déjà centrée sur zéro. L'erreur-type diminue comme la racine du nombre de jours : pour un retour lent, il faut des années de données.

:::point id=P3 type=nombre reponse="-3.2"
Une statistique vaut −1,6. Avec quatre fois plus de jours et le même coefficient, que devient-elle, à peu près ?
:::

## La fausse relation {#S5}

:::definition id=def-fallacieuse titre="Régression fallacieuse"
Une régression entre deux séries qui errent, sans lien réel, mais avec un R² élevé et une pente en apparence très sûre. Ses restes errent eux aussi.
:::

La statistique de Durbin-Watson vaut à peu près $2(1 - r)$, où $r$ est l'autocorrélation des restes. Près de 2, les restes n'ont pas de mémoire. Près de 0, il faut se méfier. Le remède habituel : régresser les variations.

:::point id=P4 type=nombre reponse="0.2"
Les restes d'une régression ont une autocorrélation de 0,9. Que vaut la statistique de Durbin-Watson, à peu près ?
:::

## Trancher {#S6}

:::propriete id=met-choix titre="Décider, dans l'ordre"
Tracer la série. Choisir entre rien, une constante et une tendance. Tester le niveau. Si le test ne rejette pas, différencier et tester à nouveau. En cas de doute, ajouter le test KPSS, qui part de l'hypothèse inverse.
:::

Différencier une série déjà stationnaire fait perdre son niveau, donc l'information sur son retour. Et tester des centaines de séries donne toujours quelques fausses alertes : au seuil de 5 %, cinq sur cent en moyenne.

:::point id=P5 type=nombre reponse="15"
On teste 300 marches au hasard au seuil de 5 %. Combien seront déclarées stationnaires par erreur, en moyenne ?
:::

## Comme un quant {#S7}

:::exemple titre="Lire une sortie de test"
Régression sur 750 jours : variation $= 0{,}25 - 0{,}05\,x_{t-1}$, erreur-type du second coefficient 0,0125. Seuil : −2,86.

--- solution ---

1. **Statistique** : $-0{,}05 \div 0{,}0125 = -4$. Elle est sous le seuil : on rejette la racine unitaire.
2. **Coefficient** : $1 - 0{,}05 = 0{,}95$.
3. **Moyenne** : la variation est nulle quand $0{,}25 = 0{,}05\,x$, donc $x = 5$.
4. **Demi-vie** : $\ln 0{,}5 \div \ln 0{,}95 \approx 13{,}5$ jours.
:::

**Ton tour.** Lance une pièce 40 fois et note la position : plus 1 pour pile, moins 1 pour face. Recommence. Trace les deux courbes et cherche si elles se ressemblent.

## Récapitulatif {#S8}

:::resume
- Racine unitaire : un choc ne s'efface pas.
- On teste $g = 0$, et l'on rejette à gauche du seuil.
- Seuil avec constante : −2,86.
- Ne pas rejeter n'est pas prouver.
- Deux séries qui errent semblent liées : regarder les restes.
- Le dessin d'abord, le test ensuite.
:::

:::references
- [mit-18-s096] couvre : la stationnarité, les racines unitaires et les séries intégrées ; en anglais.
- [hyndman-prevision] couvre : la différenciation et les tests de racine unitaire, dont KPSS ; en anglais.
:::
