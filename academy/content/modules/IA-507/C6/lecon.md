## Le camion de 15 tonnes {#S1}

:::presentation
Un modèle donne un nombre. La science demande autre chose : à quel point ce nombre peut être faux, pourquoi, et jusqu'où il tient. Tu apprends à séparer le hasard de l'ignorance, à repérer une question hors du domaine appris, et à vérifier une marge d'erreur au lieu de la croire.
:::

:::objectifs
- Séparer deux sortes d'incertitude.
- Lire le désaccord d'un ensemble de réseaux, et connaître sa limite.
- Repérer une question hors du domaine appris.
- Comparer une marge annoncée à des mesures neuves.
:::

## Hasard ou ignorance {#S2}

:::definition id=def-sortes titre="Deux sortes d'incertitude"
L'incertitude **aléatoire** vient du hasard des mesures ou du phénomène : elle reste, même quand la loi est connue. L'incertitude **épistémique** vient de ce que l'on ignore : elle peut reculer avec de nouvelles données ou un meilleur modèle.
:::

Prends la moyenne de $n$ mesures indépendantes, chacune de variance $v$. Pour la mesure suivante, l'erreur a une variance de $v + v/n$. Le premier terme est le bruit. Le second est ton ignorance de la vraie moyenne.

La frontière dépend de ce que l'on mesure. Avec un meilleur capteur, une partie du bruit disparaît aussi. On sépare donc les deux sortes **pour une expérience donnée**.

:::point id=P1 type=nombre reponse="8"
Ton modèle est la moyenne de 3 mesures indépendantes, chacune de variance 6. Quelle est la variance de ton erreur sur la prochaine mesure ?
:::

:::attention
En 2009, Jacques Laskar et M. Gastineau ont calculé 2 501 avenirs du Système solaire sur 5 milliards d'années. Dans 1 % des cas, l'orbite de Mercure s'allonge assez pour permettre un choc avec Vénus ou le Soleil. Ce pourcentage décrit surtout notre ignorance du départ. Il n'annonce pas un choc.
:::

## Plusieurs réseaux, un désaccord {#S3}

Un réseau entraîné avec l'erreur au carré ne donne qu'un nombre : sa réponse. Pour qu'il annonce aussi son bruit, on lui ajoute une seconde sortie.

:::definition id=def-perte titre="Un réseau à deux sorties"
Pour une entrée $x$, le réseau donne une réponse $m(x)$ et une variance $v(x) > 0$. Pour une mesure $y$, sa perte est $\frac{1}{2}\ln v + \frac{(y - m)^2}{2v}$. C'est, à une constante près, moins le logarithme de la densité d'une loi normale de moyenne $m$ et de variance $v$ : on l'appelle **perte gaussienne**.
:::

Pour garder $v$ positive, le réseau peut calculer un nombre $s$ quelconque, puis prendre $v = e^s$.

:::propriete id=prop-bruit titre="La variance apprise"
En un point où la réponse $m$ est fixée, la perte moyenne est la plus petite quand $v$ est la moyenne des $(y - m)^2$.
:::

:::demonstration de=prop-bruit
Notons $c > 0$ la moyenne des $(y - m)^2$. La perte moyenne vaut $\frac{1}{2}\ln v + \frac{c}{2v}$. Sa pente en $v$ est $\frac{1}{2v} - \frac{c}{2v^2} = \frac{v - c}{2v^2}$. Elle est négative avant $c$, positive après : le minimum est en $v = c$.
:::

Un petit cas : deux mesures au même point, avec des erreurs de $-3$ et $+3$, donc $c = 9$. La perte vaut 4,5 pour $v = 1$, environ 1,599 pour $v = 9$ et environ 2,253 pour $v = 81$. Se croire trop précis coûte cher. Se croire trop imprécis aussi.

:::attention
$v(x)$ est une **estimation**, qui peut être fausse. Si $m$ se trompe, son erreur est comptée comme du bruit. Si le réseau récite ses données, $v$ devient trop petite. Hors du domaine, aucune mesure ne l'a corrigée. On la compare donc à la dispersion d'essais répétés, quand on peut en faire.
:::

On entraîne maintenant plusieurs réseaux de ce type sur les mêmes données, avec des poids de départ différents. Au point étudié, les deux sorties du réseau $k$ sont $m_k$ et $v_k$. On note $m$ la moyenne des réponses.

:::propriete id=prop-total titre="Le total est le bruit plus le désaccord"
On choisit un réseau au hasard, puis on tire une mesure $Y$ selon lui, avec la moyenne $m_k$ et la variance $v_k$. La variance de $Y$ est la moyenne des $v_k$, plus la variance des $m_k$.
:::

:::demonstration de=prop-total
On écrit $Y - m = (Y - m_k) + (m_k - m)$, puis on élève au carré. Pour un réseau fixé, $Y - m_k$ vaut $0$ en moyenne : le double produit s'annule. Il reste $v_k + (m_k - m)^2$. On fait la moyenne sur les réseaux : le premier terme donne la moyenne des bruits, le second donne la variance des réponses.
:::

Le premier terme estime la part du hasard, le second donne un indice de l'ignorance. Ce partage décrit ce que disent les réseaux : il ne vaut pour le monde réel que si leurs sorties sont justes.

:::point id=P2 type=nombre reponse="9"
Deux réseaux répondent 7 et 11. Chacun annonce un bruit de variance 5. Quelle est la variance totale ?
:::

:::attention
Le désaccord ne montre pas une erreur commune à tous les réseaux. Si chaque erreur contient un défaut commun de variance $a$ et un défaut propre de variance $b$, indépendants, la moyenne de $n$ réseaux garde une erreur de variance $a + b/n$. Ajouter des réseaux ne touche pas à $a$.
:::

## Hors du domaine {#S4}

:::definition id=def-domaine titre="Domaine appris"
C'est la région où le modèle a vu assez d'exemples pour que sa réponse soit vérifiée. Répondre au-dehors s'appelle **extrapoler**.
:::

Deux lois peuvent passer par les mêmes mesures et se séparer ailleurs. Ici, A est $x^2$, et B lui ajoute un produit nul en 1, 2 et 3.

:::python
```python
def a(x):
    return x**2

def b(x):
    p = (x-1)*(x-2)*(x-3)
    return x**2 + p

for x in [1, 2, 3, 4, 6, 20]:
    print(x, b(x) - a(x))
```
:::

L'écart est nul sur les trois mesures. Il vaut 6 en 4, 60 en 6 et 5 814 en 20. Les données ne disent pas laquelle croire : il faut une mesure de plus, ou une raison physique.

:::methode titre="Avant d'accepter une réponse"
1. Calcule la distance de la question à l'exemple vu le plus proche.
2. Regarde les grandeurs ensemble, pas une par une.
3. Compare cette distance à celles où le modèle a été vérifié.
4. Au-delà, donne la main à un calcul classique ou à une mesure.
:::

:::point id=P3 type=nombre reponse="4.4"
Les données ont une moyenne de 30 et un écart-type de 5. On interroge le modèle à 52. À combien d'écarts-types de la moyenne est-ce ?
:::

## Valider avant de croire {#S5}

:::definition id=def-couverture titre="Couverture"
C'est la part des mesures neuves qui tombent dans les intervalles annoncés. Pour des intervalles à 90 %, on attend une couverture proche de 90 %. Nettement plus bas, le modèle est trop sûr de lui. Nettement plus haut, ses intervalles sont trop larges. L'écart se juge selon le nombre de mesures : pour $n$ mesures indépendantes, le nombre de mesures dehors a un écart-type de $\sqrt{n \times 0{,}9 \times 0{,}1}$.
:::

Une couverture de 75 % sur 4 mesures ne prouve rien. Avec de bons intervalles à 90 %, la chance d'avoir au moins une mesure dehors vaut $1 - 0{,}9^4 \approx 0{,}34$. Sur 300 mesures, 75 % est trop bas : 75 mesures sont dehors pour 30 attendues, avec un écart-type d'environ 5.

Une bonne couverture dans le domaine ne dit rien du dehors. On met donc de côté des essais qui ressemblent à l'usage futur : une machine entière, une période entière, une plage de températures.

Lire des articles demande la même prudence. Nick McGreivy et Ammar Hakim ont relu 76 articles qui disent battre une méthode classique sur des équations de fluides : dans 60 cas, la référence était trop faible. Ils signalent aussi des indices que les mauvais résultats sont trop peu publiés, sans en faire une preuve.

:::point id=P4 type=nombre reponse="20"
Des intervalles à 90 %. Sur 500 mesures neuves, 430 tombent dedans. Combien sont dehors en plus de ce qui était prévu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le réseau est sûr de lui à 1 200 degrés »"
Cas inventé. Un réseau remplace la simulation d'un four. Il a appris entre 400 et 900 degrés. À 1 200, cinq réseaux sont d'accord à 1 % près. Peut-on s'en servir ?

--- solution ---

Pour raisonner, sépare trois questions. Le bruit : la variance annoncée n'a été réglée qu'entre 400 et 900. L'ignorance : l'accord des cinq réseaux est un indice, mais ils ont appris des mêmes données. Le domaine : 1 200 est à 300 degrés de l'exemple le plus proche.

À dire en deux phrases : « Leur accord ne vérifie rien à 1 200 degrés, car ils peuvent partager la même erreur. Je lance quelques simulations classiques à cette température, je compare, et je n'élargis le domaine que si l'erreur reste sous le seuil fixé d'avance. »
:::

## Récapitulatif {#S7}

:::resume
- Le hasard reste ; l'ignorance recule avec les données.
- Une seconde sortie, réglée par la perte gaussienne, estime le bruit.
- Variance totale : bruit moyen plus désaccord.
- Un accord entre réseaux peut cacher une erreur commune.
- Le domaine a des trous : mesure la distance aux exemples.
- Une marge se vérifie sur assez d'essais neufs, semblables à l'usage futur.
:::

:::references
- [laskar-2009] couvre : les 2 501 avenirs calculés du Système solaire et la part où l'orbite de Mercure s'allonge. En anglais.
- [mcgreivy-2024] couvre : les références trop faibles dans 60 articles sur 76, et les indices d'un biais de publication. En anglais.
:::
