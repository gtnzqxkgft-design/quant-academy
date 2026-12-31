## Mille motifs, deux nombres {#S1}

:::presentation
Un réseau peut résumer une donnée en quelques nombres, puis la redessiner. Pour créer du neuf, on voudrait tirer ces nombres au sort. Tu apprends à quel prix c'est possible, comment corriger un réseau à travers un tirage, et pourquoi le résumé se vide parfois.
:::

:::objectifs
- Séparer les deux termes de la perte, et dire ce que chacun protège.
- Faire passer un gradient à travers un tirage au sort.
- Trouver, dans un cas linéaire, à partir de quand le résumé ne sert plus.
:::

## Résumer, puis créer {#S2}

:::definition id=def-vae titre="Auto-encodeur variationnel"
L'encodeur lit une donnée $x$ et rend une moyenne $m$ et un écart-type $s$. On tire un résumé $z$ dans la loi normale de moyenne $m$ et d'écart-type $s$. Le décodeur redessine $x$ à partir de $z$. Pour créer, on tire $z$ dans la loi normale standard, de moyenne 0 et d'écart-type 1, puis on décode. En anglais : *variational autoencoder*, abrégé en VAE.
:::

Un auto-encodeur simple rend un point au lieu d'un nuage. Rien ne l'oblige alors à remplir l'espace entre deux résumés, et un tirage au sort peut tomber dans un vide.

:::point id=P1 type=nombre reponse="10000"
Un résumé contient 4 nombres. On coupe chaque axe en 10 tranches. Combien de cases obtient-on ?
:::

## Les deux termes de la perte {#S3}

:::propriete id=prop-termes titre="Dessin et divergence"
Pour une donnée $x$, un dessin $\hat{x}$ et une tolérance $v$ (la variance de l'erreur que le décodeur s'autorise), la perte d'un tirage vaut, à une constante près si $v$ est fixée :

$$\frac{(x - \hat{x})^2}{2v} + \frac{m^2 + s^2 - 1 - \ln(s^2)}{2}$$

Le premier terme mesure l'erreur du dessin. Le second est la divergence de Kullback-Leibler entre le nuage et la loi normale standard. Il est nul quand $m = 0$ et $s = 1$.
:::

Quand rien n'est précisé, on prend $v = 1$. Avec plusieurs pixels, on additionne les erreurs. Avec plusieurs nombres dans le résumé, on additionne les divergences.

D'où vient cette somme ? De la borne inférieure de l'évidence, vue au chapitre précédent. Notons $p(x)$ la vraisemblance de $x$ : la densité que le modèle donne à cette donnée. La perte, moyennée sur le bruit du tirage, vérifie :

$$-\ln p(x) = \text{perte moyenne} + c - D(x)$$

Ici $c = \frac{1}{2}\ln(2\pi v)$ ne dépend que de la tolérance. $D(x)$ est la divergence entre le nuage de l'encodeur et la loi exacte de $z$ quand on connaît $x$.

Une divergence n'est pas négative. Donc $\ln p(x)$ est au moins égal à $-(\text{perte moyenne} + c)$ : voilà la borne. Elle est l'opposé de la perte moyenne, à une constante près. Baisser la perte moyenne, c'est monter la borne. Et la borne touche $\ln p(x)$ quand $D(x) = 0$, c'est-à-dire quand le nuage est la loi exacte.

:::attention
Ne confonds pas les deux divergences. Celle de la perte compare le nuage à la loi standard, et on sait la calculer. $D(x)$ compare le nuage à la loi exacte de $z$ sachant $x$, le plus souvent inconnue.
:::

:::attention
Faire la moyenne des erreurs sur les pixels, au lieu de leur somme, divise un seul des deux termes. Le minimum se déplace.
:::

:::point id=P2 type=nombre reponse="2.5"
La donnée vaut 5, le dessin vaut 3, la tolérance vaut 1. Le nuage a pour moyenne 1 et pour écart-type 1. Combien vaut la perte ?
:::

## Un gradient à travers un tirage {#S4}

:::propriete id=prop-tirage titre="Sortir le hasard"
On tire $e$ dans la loi normale standard, puis on pose $z = m + s\,e$. Pour la perte $f = \frac{(z - x)^2}{2}$, les pentes à bruit fixé sont $z - x$ par rapport à $m$, et $(z - x)\,e$ par rapport à $s$. Leur moyenne sur les tirages est la pente de la perte moyenne.
:::

:::demonstration de=prop-tirage
On écrit $z - x = (m - x) + s\,e$. Le bruit vérifie : moyenne de $e$ égale à 0, moyenne de $e^2$ égale à 1.

La moyenne de $(z - x)^2$ vaut donc $(m - x)^2 + s^2$, car le double produit a une moyenne nulle. La perte moyenne est $\frac{(m - x)^2 + s^2}{2}$. Ses pentes sont $m - x$ et $s$.

De l'autre côté, la moyenne de $z - x$ vaut $m - x$. La moyenne de $(z - x)\,e = (m - x)\,e + s\,e^2$ vaut $s$. Les deux calculs se rejoignent.
:::

Cette écriture s'appelle le reparamétrage. Elle demande que $z$ varie sans saut avec $m$ et $s$. Pour un résumé à pile ou face, où $z$ vaut 1 si $u < p$ et 0 sinon, elle échoue : à $u$ fixé, la pente de $z$ est nulle presque partout, alors que la moyenne de $z$, qui vaut $p$, a une pente de 1.

:::point id=P3 type=nombre reponse="10"
$x = 2$, $m = 1$, $s = 3$, et le bruit tiré vaut $e = 2$. Quelle est la pente de $\frac{(z - x)^2}{2}$ par rapport à $s$ ?
:::

## Quand le résumé ne sert plus {#S5}

On parle d'effondrement quand l'encodeur rend la loi standard pour chaque donnée. La divergence est alors nulle, et $z$ ne dit plus rien de $x$.

:::propriete id=prop-effondre titre="Le seuil, dans un cas linéaire"
Les données ont une moyenne nulle et une variance $V$. Le décodeur dessine $w z$, avec une tolérance fixée $v$. Si $v < V$, le meilleur modèle vérifie $w^2 = V - v$. Si $v \geq V$, le meilleur modèle est $w = 0$ : le résumé ne sert à rien.
:::

:::demonstration de=prop-effondre
Avec $z$ de loi standard, la donnée créée suit une loi normale de moyenne 0 et de variance $T = w^2 + v$. Donc $-\ln p(x) = \frac{1}{2}\ln(2\pi T) + \frac{x^2}{2T}$.

Pour $x$ donné, la loi exacte de $z$ est normale, de moyenne $\frac{w x}{T}$ et de variance $\frac{v}{T}$. L'encodeur rend lui aussi une loi normale : il peut rendre exactement celle-là. Alors $D(x) = 0$, et c'est le meilleur encodeur possible.

La relation entre la perte et la vraisemblance devient une égalité simple : perte moyenne $+\, c = -\ln p(x)$. On prend la moyenne sur les données, où $x^2$ vaut $V$ en moyenne. Comme $v$ est fixée, $c$ est une constante. La perte moyenne vaut donc, à une constante près, $\frac{1}{2}\left(\ln T + \frac{V}{T}\right)$.

Sa pente par rapport à $T$ vaut $\frac{T - V}{2T^2}$. Elle est négative avant $V$, positive après. Or $T$ ne peut pas descendre sous $v$.

Si $v < V$, le minimum est en $T = V$, donc $w^2 = V - v$. Si $v \geq V$, la perte monte dès le départ : le minimum est en $T = v$, donc $w = 0$. Le nuage a alors pour moyenne 0 et pour variance 1, et sa divergence avec la loi standard est nulle.
:::

Le programme suivant ne connaît pas ce résultat. Il descend les pentes des deux termes, pour des données de variance 4 et trois tolérances. L'encodeur rend la moyenne $a x$ et une variance commune. La moyenne sur le bruit est calculée exactement, donc il n'y a aucun hasard.

:::python
```python
import math

V = 4                                  # variance des données
for v in (1, 3, 5):                    # tolérance du décodeur
    w, a, s2 = 0.5, 0.5, 1.0
    for t in range(20000):
        rate = 1 - w * a               # part de x qui manque au dessin
        dw = (-rate * a * V + w * s2) / v
        da = -rate * w * V / v + a * V
        ds = w * w / (2 * v) + 0.5 - 0.5 / s2
        w = w - 0.05 * dw
        a = a - 0.05 * da
        s2 = s2 - 0.05 * ds
    kl = (a * a * V + s2 - 1 - math.log(s2)) / 2
    print(f'tolérance {v}   w {w:.2f}   variance {s2:.2f}   divergence {kl:.2f}')
```
:::

La théorie prévoit $w = \sqrt{3} \approx 1{,}73$ pour une tolérance de 1, puis $w = 1$ pour une tolérance de 3, et $w = 0$ pour une tolérance de 5. La divergence moyenne vaut $\frac{1}{2}\ln(V/v)$ tant que $v < V$ : environ 0,69, puis 0,14, puis 0. Compare avec ce que le programme affiche.

Beaucoup de travaux accusent le terme de divergence. En 2019, Lucas et ses coauteurs répondent que, dans le cas linéaire, la borne n'ajoute aucun maximum local à ceux de la vraisemblance. Autrement dit, entraîner avec la perte à deux termes n'y crée pas de nouveau piège. Leur preuve s'arrête au cas linéaire. Pour les réseaux profonds, leur appui est expérimental. Dans leurs essais, introduire la divergence peu à peu réduit le problème.

:::methode titre="Chercher un effondrement"
1. Trace les deux termes séparément.
2. Calcule la divergence moyenne de chaque nombre du résumé.
3. Change $z$ et regarde si le dessin change.
4. Vérifie la tolérance, puis le poids de la divergence, avant de changer de réseau.
:::

:::point id=P4 type=nombre reponse="3"
Les données ont une variance de 7, la tolérance vaut 4. Quel est le meilleur $w^2$ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La perte est bonne, mais tous les dessins se ressemblent »"
La reconstruction s'est arrêtée à un niveau moyen. La divergence vaut 0,002. Que fais-tu ?

--- solution ---

Je pars de la divergence : à 0,002, l'encodeur rend presque la loi standard pour chaque donnée. Le décodeur dessine donc sans savoir quelle donnée il doit redessiner. Je cherche ensuite pourquoi z n'est pas rentable : erreurs moyennées au lieu d'être sommées, tolérance trop grande, poids trop fort dès le début, ou décodeur qui devine tout seul.

En deux phrases : « Le résumé ne sert plus, je le vérifie en changeant z à la main. Je contrôle l'échelle des deux termes et la tolérance, puis j'essaie d'introduire la divergence peu à peu. »
:::

## Récapitulatif {#S7}

:::resume
- L'encodeur rend un nuage, pas un point.
- Deux termes : l'erreur du dessin, et la divergence.
- On tire le bruit à part : $z = m + s\,e$.
- La pente obtenue est bruitée, et juste en moyenne.
- Cas linéaire : si la tolérance atteint la variance des données, le résumé ne sert plus.
:::

:::references
- [lucas-2019] couvre : l'effondrement dans le cas linéaire, et la réponse à ceux qui accusent la divergence. En anglais.
- [lucas-ar5iv-2019] couvre : l'essai d'introduction progressive de la divergence. En anglais.
- [blei-2017] couvre : l'inférence variationnelle, dont vient la borne utilisée ici. En anglais.
:::
