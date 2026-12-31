## Mille candidats {#S1}

:::presentation
Tu sais borner l'écart entre l'erreur mesurée d'un modèle et sa vraie erreur. Mais apprendre, c'est choisir parmi beaucoup de modèles, et le vainqueur a peut-être eu de la chance. Tu apprends à garantir toutes les notes à la fois, à calculer combien d'exemples cela demande, et à voir quand le calcul ne promet plus rien.
:::

:::objectifs
- Passer d'un modèle à une famille finie par la borne de l'union.
- Calculer le nombre d'exemples pour une marge et un risque donnés.
- Borner la vraie erreur du modèle choisi.
- Reconnaître les cas où la formule ne s'applique pas, ou n'apprend rien.
:::

## D'un modèle à plusieurs {#S2}

On note $\gamma$ (gamma) la marge, $n$ le nombre d'exemples et $k$ le nombre de modèles. Pour un seul modèle, fixé d'avance, l'inégalité de Hoeffding dit que sa note s'écarte de sa vraie erreur de plus de $\gamma$ avec une chance d'au plus $2e^{-2n\gamma^2}$. Les exemples doivent être tirés indépendamment, et ressembler aux cas futurs.

:::propriete id=prop-union titre="La borne de l'union"
La chance qu'au moins un évènement arrive ne dépasse pas la somme de leurs chances. Pour $k$ modèles fixés d'avance, la chance qu'au moins une note trompe est donc d'au plus $2k\,e^{-2n\gamma^2}$.
:::

:::demonstration de=prop-union
Prends deux évènements A et B. Coupe « A ou B » en deux morceaux qui ne se recouvrent pas : A, puis la partie de B qui est hors de A. La chance de « A ou B » est la somme des deux. Le deuxième morceau est contenu dans B, donc sa chance ne dépasse pas celle de B. On obtient $P(A \text{ ou } B) \le P(A) + P(B)$. On ajoute ensuite les évènements un par un, jusqu'à $k$. L'indépendance des modèles n'a pas servi.
:::

:::point id=P1 type=nombre reponse="2" unite="%"
Cinq modèles ont chacun au plus 0,4 % de risque d'être mal notés. Quelle borne pour le risque qu'au moins une note trompe, en % ?
:::

:::attention
Une borne de 100 % ou plus n'annonce pas une catastrophe. Elle dit seulement que ce calcul n'apprend rien.
:::

## Le nombre d'exemples {#S3}

:::propriete id=prop-taille titre="Une taille suffisante"
Soit $\delta$ (delta) le risque total accepté. Si $n \ge \frac{1}{2\gamma^2}\ln\left(\frac{2k}{\delta}\right)$, alors, avec une probabilité d'au moins $1 - \delta$, les $k$ notes sont toutes à $\gamma$ au plus de la vraie erreur.
:::

:::demonstration de=prop-taille
On veut $2k\,e^{-2n\gamma^2} \le \delta$. On divise par $2k$ : $e^{-2n\gamma^2} \le \frac{\delta}{2k}$. On prend le logarithme, qui garde l'ordre : $-2n\gamma^2 \le \ln\left(\frac{\delta}{2k}\right)$. On change les signes, donc le sens : $2n\gamma^2 \ge \ln\left(\frac{2k}{\delta}\right)$. On divise par $2\gamma^2$, qui est positif.
:::

Regarde le prix de chaque demande dans cette formule. La marge est au carré : la diviser par 10 multiplie $n$ par 100. Le nombre de modèles et le risque sont dans le logarithme : multiplier $k$ par 10, ou diviser $\delta$ par 10, ajoute le même nombre d'exemples.

:::python
```python
import math

def taille(k, g, d):
    a = math.log(2 * k / d)
    return math.ceil(a / (2 * g * g))

for k in [1, 10, 100, 1000, 10**6]:
    print(k, taille(k, 0.05, 0.05))
```
:::

Le programme affiche 738, 1199, 1659, 2120 et 3501 exemples. D'une ligne à l'autre, tant que $k$ est multiplié par 10, on ajoute environ 460 exemples. La dernière ligne multiplie $k$ par mille : on ajoute trois fois cela.

Il existe un cas où la précision coûte moins cher. Il demande une hypothèse forte : un des modèles de la famille ne se trompe pas du tout.

:::propriete id=prop-zero titre="Quand un modèle ne se trompe pas"
Suppose que la famille contient un modèle de vraie erreur nulle, et que l'on choisit un modèle à zéro erreur mesurée. Soit $\varepsilon$ (epsilon) la vraie erreur que l'on accepte. Si $n \ge \frac{1}{\varepsilon}\ln\left(\frac{k}{\delta}\right)$, alors, avec une probabilité d'au moins $1 - \delta$, le modèle choisi a une vraie erreur d'au plus $\varepsilon$.
:::

:::demonstration de=prop-zero
Le modèle sans erreur a une note de zéro : on trouve donc au moins un modèle à choisir. Prends maintenant un mauvais modèle, de vraie erreur plus grande que $\varepsilon$. Il répond juste à un exemple avec une chance d'au plus $1 - \varepsilon$, et à $n$ exemples indépendants avec une chance d'au plus $(1 - \varepsilon)^n$. Il y a au plus $k$ mauvais modèles. Par la borne de l'union, la chance que l'un d'eux ait zéro erreur mesurée est d'au plus $k(1 - \varepsilon)^n \le k\,e^{-\varepsilon n}$, car $1 - \varepsilon \le e^{-\varepsilon}$. Ce nombre est d'au plus $\delta$ dès que $n \ge \frac{1}{\varepsilon}\ln\left(\frac{k}{\delta}\right)$.
:::

Avec $k = 1000$, $\varepsilon = 0{,}05$ et $\delta = 0{,}05$, 199 exemples suffisent. Ici, $\varepsilon$ n'est pas au carré : le diviser par 2 ne fait que doubler la taille.

:::point id=P2 type=nombre reponse="250"
$\ln(2k/\delta) = 5$ et $\gamma = 0{,}1$. Combien d'exemples suffisent, avec la formule générale ?
:::

## Ce que vaut le modèle choisi {#S4}

:::propriete id=prop-choix titre="À deux marges du meilleur"
Si toutes les notes sont à $\gamma$ au plus de la vraie erreur, le modèle qui a la plus petite erreur mesurée a une vraie erreur d'au plus celle du meilleur de la famille, plus $2\gamma$.
:::

:::demonstration de=prop-choix
Soit M le meilleur modèle, C le modèle choisi. La vraie erreur de C ne dépasse pas sa note plus $\gamma$. Sa note ne dépasse pas celle de M, sinon on aurait choisi M. La note de M ne dépasse pas sa vraie erreur plus $\gamma$. En mettant les trois bout à bout, la vraie erreur de C ne dépasse pas celle de M plus $2\gamma$.
:::

:::definition id=def-pac titre="Probablement approximativement correct"
Le modèle choisi est « approximativement » le meilleur, à $2\gamma$ près, et cela arrive « probablement », avec une chance d'au moins $1 - \delta$. L'expression vient d'un article de Leslie Valiant paru en 1984.
:::

:::point id=P3 type=nombre reponse="8" unite="%"
Le meilleur modèle a 6 % de vraie erreur. Chaque note est à 1 point au plus de la vérité. Au pire, quelle vraie erreur a le modèle choisi, en % ?
:::

:::methode titre="Trop d'erreur : que changer ?"
1. Estime ce que coûte la marge : au plus $2\gamma$.
2. Si ce coût est grand, ajoute des exemples, ou réduis la famille.
3. S'il est petit, le problème vient de la famille : élargis-la, puis recalcule $n$.
:::

## Quand la formule se tait {#S5}

**La famille est infinie.** Un seuil réel donne une infinité de modèles, et la formule n'a plus de nombre à donner. Si chaque réglage est écrit sur un nombre fini de bits, la famille redevient finie : $d$ réglages de $b$ bits font au plus $2^{db}$ modèles, et $\ln k$ vaut au plus $db \ln 2$. Le nombre d'exemples suit alors le nombre de réglages.

**La borne est trop large.** Avec un million de réglages de 32 bits et une marge de 0,1, elle demande plus d'un milliard d'exemples. Cette taille est suffisante. La formule ne dit pas ce qui arrive avec moins.

**La famille dépend des exemples.** Voici un cas où la règle, mal employée, échoue. On écrit un programme après avoir vu 738 exemples oui-non : il les récite, et répond au hasard ailleurs. Son erreur mesurée est de 0 %, sa vraie erreur d'environ 50 %. Avec $k = 1$, la formule annonçait 5 points d'écart au plus, avec 5 % de risque. L'inégalité n'est pas fausse : elle demandait un modèle fixé avant les exemples. Ici, d'autres exemples auraient donné un autre programme.

:::attention
Regarder les erreurs, retoucher le modèle, puis le noter sur les mêmes exemples casse la même condition. Compte tous les modèles que tu aurais pu obtenir, ou juge le dernier sur des exemples neufs.
:::

:::point id=P4 type=nombre reponse="81"
Un modèle a 4 réglages. Chacun prend 3 valeurs possibles. Combien vaut $k$ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre modèle a 4 % d'erreur, choisi parmi 1 000 »"
Exemple inventé. L'erreur a été mesurée sur 500 exemples, ceux qui ont servi à choisir. Que vaut ce chiffre ?

--- solution ---

**Raisonner.** Cherche d'abord la marge. Avec $k = 1000$ et $\delta = 0{,}05$, $\ln(2k/\delta) \approx 10{,}6$. Donc $\gamma = \sqrt{10{,}6 / 1000} \approx 0{,}103$ : environ 10 points. La vraie erreur peut monter à 14 %. Demande ensuite si les mille modèles étaient fixés avant de voir les exemples. Sinon, même cette marge ne tient plus.

**Le dire.** « Choisi parmi mille sur 500 exemples, ce 4 % est garanti à 10 points près seulement. Je le mesurerais à nouveau sur des exemples neufs : il n'y aurait plus qu'un modèle à juger, et la marge serait plus petite. »
:::

## Récapitulatif {#S7}

:::resume
- La somme des risques est un plafond, même si les modèles sont liés.
- Taille suffisante : $n \ge \frac{1}{2\gamma^2}\ln\left(\frac{2k}{\delta}\right)$.
- La marge coûte cher, le nombre de modèles coûte peu.
- Le modèle choisi est à $2\gamma$ au plus du meilleur, sauf avec un risque $\delta$.
- La famille se fixe avant de voir les exemples.
- Suffisant ne veut pas dire nécessaire.
:::

:::references
- [ng-cs229-2019] couvre : le passage de Hoeffding à une famille finie, et la taille suffisante. En anglais.
- [acm-valiant-bibliographie] couvre : l'origine de l'expression « probablement approximativement correct ». En anglais.
- [acm-valiant-2010] couvre : le prix Turing 2010 de Leslie Valiant. En anglais.
- [dwork-2015] couvre : les garanties qui supposent une analyse fixée avant de voir les données. En anglais.
:::
