## L'argent n'est jamais gratuit {#S1}

:::presentation
Un dirigeant a de l'argent et deux idées. Laquelle choisir, et comment en être sûr ? Lumivale, trois cinémas de quartier, hésite entre un balcon et un grand écran. Quatre juges vont donner leur avis : la VAN, le TRI, le délai et l'indice. Ils ne sont pas d'accord. Tu apprends à les calculer, à prouver lequel croire, et à dire quand les autres se trompent.
:::

:::objectifs
- Calculer une valeur actuelle nette et décider ; montrer pourquoi elle met d'accord tous les associés.
- Trouver un taux de rendement interne, et repérer les cas où il trompe.
- Choisir entre deux projets qui s'excluent, et utiliser un délai ou un indice sans se faire piéger.
:::

La **finance d'entreprise** (*corporate finance*) étudie les décisions d'argent d'un dirigeant. Toutes les entreprises et tous les projets de ce chapitre sont fictifs. Quatre conventions valent partout. L'année $0$ est aujourd'hui. L'investissement est payé en année $0$ et les autres flux tombent en fin d'année. Un flux est positif quand l'argent entre, négatif quand il sort. L'impôt est ignoré, et les flux sont donnés : le chapitre suivant apprend à les construire.

:::definition id=def-taux-exige titre="Coût d'opportunité et taux exigé"
Le **coût d'opportunité** d'une somme est ce qu'elle rapporterait dans son meilleur autre emploi **de même risque**.

Écrit en pourcentage par an, c'est le **taux exigé** du projet, noté $k$.
:::

Ce taux, tu l'as écrit $r$ pour une obligation, puis $k$ pour une action. Il dépend du risque du projet, et non de l'endroit où dort l'argent. Une somme déjà en caisse a donc le même coût qu'une somme empruntée aux associés : ils pourraient la reprendre et la placer.

:::finance faits="livret_a_taux_aout_2026_pct"
Le Livret A verse $1{,}7$ % par an depuis le 1er août 2026. Prêter $10\,000$ € pendant un an à un ami, sans intérêt, coûte donc $170$ €, même s'il rend tout. Un livret garanti ne convient pas pour juger un cinéma : le risque n'est pas le même.
:::

:::point id=P1 type=nombre reponse="122.4" unite="€" tolerance="0.05"
Exemple fictif. Tu prêtes $1\,500$ € à une amie, qui te rend $1\,500$ € dans deux ans. Au même risque, ton argent aurait rapporté $4$ % par an. Combien ce service te coûte-t-il, compté dans deux ans, en €, au centime ?
:::

## La VAN tranche {#S2}

Additionner des flux de dates différentes n'a pas de sens : on mélange des euros qui ne valent pas la même chose. On les ramène donc tous à aujourd'hui, puis on additionne.

:::definition id=def-van titre="Valeur actuelle nette"
La **valeur actuelle nette**, ou **VAN** (*net present value*), est la somme de tous les flux d'un projet, ramenés à aujourd'hui au taux exigé $k$ :
$$\text{VAN} = -I + \frac{F_1}{1+k} + \frac{F_2}{(1+k)^2} + \dots + \frac{F_n}{(1+k)^n}.$$

$I$ est l'investissement, payé en année $0$ ; $F_t$ est le flux de l'année $t$, avec son signe ; $n$ est la dernière année.
:::

La règle de décision tient en une ligne. VAN positive : le projet fait mieux que l'autre emploi de même risque, on l'accepte. VAN négative : on le refuse. VAN nulle : il fait exactement aussi bien.

:::exemple titre="Le balcon de Lumivale"
Exemple fictif, en k€. On paie $200$ aujourd'hui, on touche $105$ par an pendant trois ans. Taux exigé : $10$ %.

--- solution ---
1. La mise ne voyage pas : $-200$.
2. Trois recettes égales forment une rente : $A_3 = \frac{1 - 1{,}10^{-3}}{0{,}10} = 2{,}487$.
3. Elles valent $105 \times 2{,}487 = 261{,}1$.
4. VAN : $261{,}1 - 200 = 61$ k€. On accepte.
:::

:::exemple titre="Une machine qui rend plus qu'elle ne coûte"
Exemple fictif, en k€. Une machine à peluches coûte $300$ et rapporte $200$, puis $100$, puis $20$. Taux exigé : $10$ %.

--- solution ---
1. Total des flux : $+20$.
2. Recettes ramenées : $181{,}82 + 82{,}64 + 15{,}03 = 279{,}49$.
3. VAN : $279{,}5 - 300 = -20{,}5$ k€. On refuse, malgré le total positif.
:::

:::attention
La mise sort aujourd'hui : on ne la divise pas. Dans beaucoup de tableurs, la fonction VAN actualise dès la première case. On lui donne les flux à partir de l'année $1$, puis on retire la mise à part.
:::

:::point id=P2 type=nombre reponse="59" unite="k€" tolerance="1"
Exemple fictif. Un projet coûte $900$ k€ aujourd'hui, rend $600$ k€ dans un an et $500$ k€ dans deux ans. Taux exigé : $10$ %. Calcule sa VAN, avec son signe, en k€, à l'unité.
:::

## Une richesse que l'on touche ce soir {#S3}

Un associé veut tout dépenser ce soir. Une autre veut tout garder pour plus tard. La VAN peut-elle les mettre d'accord ?

:::exemple titre="La moto et le mariage"
Exemple fictif, en k€. Un projet prend $100$ aujourd'hui et rend $132$ dans un an. On prête et on emprunte à $10$ %.

--- solution ---
1. Sans projet : $100$ ce soir, ou $110$ dans un an.
2. Avec le projet, le pressé emprunte $132/1{,}10 = 120$ ce soir. Le projet rembourse la banque.
3. Avec le projet, la patiente touche $132$ dans un an.
4. Gain : $20$ ce soir, ou $22$ dans un an. La VAN vaut $20$, et $20 \times 1{,}10 = 22$.
:::

:::propriete id=prop-richesse titre="La VAN enrichit tout actionnaire"
On suppose que l'on peut prêter et emprunter au **même** taux $k$. Alors faire un projet augmente la richesse d'aujourd'hui d'un montant égal à sa VAN, quelle que soit la date à laquelle on veut dépenser.
:::

:::demonstration de=prop-richesse
**Idée.** On emprunte aujourd'hui contre chaque flux futur, et le projet rembourse.

1. Contre un flux positif $F_t$, on emprunte aujourd'hui $\frac{F_t}{(1+k)^t}$. Dans $t$ années, on doit exactement $F_t$. Contre un flux négatif, on place la même somme : elle paiera la dépense.
2. Tous les flux futurs sont alors absorbés. Il reste, aujourd'hui, la somme $\frac{F_1}{1+k} + \dots + \frac{F_n}{(1+k)^n}$.
3. On paie la mise $I$ avec cette somme. L'écart est la VAN : on dispose ce soir de sa richesse de départ, **plus** la VAN.
4. Celui qui veut dépenser à la date $t$ place le tout au taux $k$. Il a, à cette date, $\text{VAN} \times (1+k)^t$ de plus. C'est du même signe que la VAN.
:::

Un dirigeant n'a donc pas à connaître les envies de chaque actionnaire. Mais la condition compte. Si l'on place à $5$ % et que l'on emprunte à $15$ %, un projet qui prend $100$ et rend $112$ plaît à la patiente ($112$ au lieu de $105$) et déplaît au pressé ($112/1{,}15 = 97{,}4$ au lieu de $100$).

:::point id=P3 type=nombre reponse="440" unite="k€"
Exemple fictif. Un projet prend $400$ k€ aujourd'hui et rend $462$ k€ dans un an. On prête et on emprunte à $5$ %. Une associée possède ces $400$ k€ et veut tout dépenser ce soir. Si le projet se fait, de combien de k€ peut-elle disposer ce soir ?
:::

## Le TRI, et quand lui faire confiance {#S4}

À $10$ %, le balcon a une VAN positive. À $40$ %, elle est négative. Entre les deux, un taux l'annule.

:::definition id=def-tri titre="Taux de rendement interne"
Un **taux de rendement interne**, ou **TRI** (*internal rate of return*), est un taux qui annule la VAN du projet :
$$-I + \frac{F_1}{1+\text{TRI}} + \dots + \frac{F_n}{(1+\text{TRI})^n} = 0.$$
:::

Avec un seul flux futur, une division suffit. Avec plusieurs, on cherche par dichotomie, comme pour le rendement d'une obligation.

:::exemple titre="Le TRI du balcon"
Exemple fictif, en k€ : $-200$, puis $+105$ pendant trois ans.

--- solution ---
1. À $26$ %, la VAN vaut $+2{,}0$. À $27$ %, elle vaut $-1{,}0$.
2. Elle s'annule entre les deux.
3. En essayant au dixième, on trouve $26{,}7$ %.
:::

:::python
```python
def van(taux, flux):
    return sum(f / (1 + taux) ** t for t, f in enumerate(flux))

def tri(flux, bas, haut):          # une mise, puis des recettes
    while haut - bas > 0.0001:
        milieu = (bas + haut) / 2
        if van(milieu, flux) > 0:
            bas = milieu
        else:
            haut = milieu
    return bas

for nom, flux in [("balcon", [-200, 105, 105, 105]),
                  ("grand écran", [-1000, 480, 480, 480])]:
    print(nom, round(van(0.10, flux)), round(100 * tri(flux, 0, 1), 1))
```
```sortie
balcon 61 26.7
grand écran 194 20.7
```
:::

:::propriete id=prop-tri titre="Quand le TRI et la VAN disent la même chose"
On suppose que le projet commence par une ou plusieurs sorties, que tous les flux suivants sont des entrées, et qu'il est jugé **seul**. Alors sa VAN s'annule pour un taux au plus. Si ce TRI existe :

- TRI $> k$ équivaut à VAN $> 0$ ;
- TRI $< k$ équivaut à VAN $< 0$.
:::

:::demonstration de=prop-tri
**Idée.** Dans ce cas, exiger davantage ne peut que faire baisser la VAN. On traite ici une sortie unique, en année $0$.

1. Pour $t \geq 1$ et $F_t > 0$, la quantité $\frac{F_t}{(1+k)^t}$ diminue strictement quand $k$ augmente.
2. La mise, elle, ne dépend pas de $k$. La VAN est donc strictement décroissante.
3. Une fonction strictement décroissante s'annule une fois au plus.
4. Si elle s'annule au TRI, elle est positive avant et négative après.
:::

Quand l'argent entre d'abord et sort ensuite, tout se retourne. Encaisser $100$ aujourd'hui et payer $120$ dans un an, c'est emprunter à $20$ %. Le TRI est alors un coût. Si l'on exige $10$ %, la VAN vaut $100 - 120/1{,}10 = -9{,}1$, malgré un TRI « élevé ».

:::point id=P4 type=nombre reponse="20" unite="%"
Exemple fictif. On paie $250$ k€ aujourd'hui, on ne touche rien dans un an, puis $360$ k€ dans deux ans. Quel est le TRI, en % par an ?
:::

## Deux tableurs, deux réponses {#S5}

Un chantier se termine souvent par une dépense : démonter, dépolluer, replanter. L'argent sort, entre, puis sort encore. La VAN n'est plus décroissante.

:::exemple titre="Le chapiteau aux deux TRI"
Exemple fictif, en k€ : $-1\,000$, puis $+2\,300$, puis $-1\,320$.

--- solution ---
1. À $10$ % : $-1\,000 + 2\,090{,}9 - 1\,090{,}9 = 0$.
2. À $20$ % : $-1\,000 + 1\,916{,}7 - 916{,}7 = 0$.
3. À $12$ %, la VAN vaut $+1{,}3$. À $25$ %, elle vaut $-4{,}8$. À $0$ %, elle vaut $-20$.
4. Le projet ne crée de la valeur qu'entre $10$ et $20$ %.
:::

:::propriete id=prop-signes titre="Compter les changements de signe"
On écrit les flux dans l'ordre des dates, sans les flux nuls. Le nombre de TRI supérieurs à $-100$ % ne dépasse pas le nombre de changements de signe.
:::

On admet ce résultat : c'est la règle des signes de Descartes, appliquée à $x = \frac{1}{1+k}$. Un seul changement donne un TRI au plus. Deux changements peuvent en donner deux, ou aucun.

:::exemple titre="Un projet sans TRI"
Exemple fictif, en k€ : $-100$, puis $+200$, puis $-110$.

--- solution ---
1. Avec $x = \frac{1}{1+k}$, la VAN vaut $-100 + 200x - 110x^2$.
2. Son maximum est atteint en $x = \frac{200}{220} = \frac{1}{1{,}10}$, donc à $10$ %.
3. Ce maximum vaut $-9{,}1$. La VAN ne s'annule pas : il n'y a pas de TRI.
4. On refuse à tout taux. La VAN a répondu, le TRI n'avait rien à dire.
:::

:::point id=P5 type=nombre reponse="10" unite="%"
Exemple fictif. Un projet a pour flux $-200$, puis $+430$, puis $-231$ k€. Un de ses TRI vaut $5$ %. Combien vaut l'autre, en % ?
:::

## Trois juges contre un {#S6}

:::definition id=def-delai titre="Délai de récupération"
Le **délai de récupération** (*payback*) est le temps qu'il faut pour que les flux, **sans les actualiser**, remboursent la mise. On suppose souvent que chaque flux arrive régulièrement au long de son année.
:::

:::definition id=def-indice titre="Indice de profitabilité"
L'**indice de profitabilité** est la valeur actuelle des flux futurs, divisée par l'investissement :
$$\text{indice} = \frac{\text{VAN} + I}{I}.$$

Il dépasse $1$ exactement quand la VAN est positive. Certains auteurs prennent plutôt $\text{VAN} / I$ : il faut dire laquelle des deux versions on emploie.
:::

Les quatre juges, pour Lumivale, à $10$ % :

| | Balcon | Grand écran | Vote |
|---|---|---|---|
| VAN | $61$ k€ | $194$ k€ | écran |
| TRI | $26{,}7$ % | $20{,}7$ % | balcon |
| Délai | $1{,}9$ an | $2{,}1$ ans | balcon |
| Indice | $1{,}31$ | $1{,}19$ | balcon |

Le délai ignore le temps et tout ce qui suit la mise récupérée. Le TRI et l'indice sont des rapports : ils ne disent pas combien d'argent est en jeu. Quand les projets s'excluent, c'est pourtant la question.

:::propriete id=prop-exclusifs titre="Choisir entre deux projets qui s'excluent"
On garde celui dont la VAN est la plus grande, au taux exigé, si elle est positive.

Pour deux projets A et B, $\text{VAN}(B) - \text{VAN}(A) = \text{VAN}(B - A)$, où « B moins A » a pour flux les différences, date par date. Le TRI de « B moins A » est le **taux de croisement** : à ce taux, les deux VAN sont égales.
:::

:::demonstration de=prop-exclusifs
**Idée.** Prendre le grand projet, c'est prendre le petit et une rallonge.

1. À chaque date, le flux de B est celui de A plus une différence.
2. On divise par $(1+k)^t$, puis on additionne : la VAN d'une somme est la somme des VAN.
3. Donc $\text{VAN}(B) > \text{VAN}(A)$ équivaut à $\text{VAN}(B - A) > 0$. La rallonge se juge comme un projet ordinaire.
:::

:::exemple titre="La rallonge de Lumivale"
Exemple fictif, en k€. Grand écran moins balcon, à $10$ %.

--- solution ---
1. Mise en plus : $1\,000 - 200 = 800$. Recettes en plus : $480 - 105 = 375$ par an.
2. VAN : $375 \times 2{,}487 - 800 = 133$.
3. TRI : $19{,}2$ %. C'est le taux de croisement.
4. À $10$ %, on prend l'écran. Au-dessus de $19{,}2$ %, on prendrait le balcon, tant que sa VAN reste positive.
:::

La taille n'est pas la seule cause de désaccord. Deux projets de même mise, l'un rapide et l'autre lent, peuvent aussi changer de rang selon le taux exigé.

L'indice garde un usage : le **budget limité**. Quand on ne peut pas tout faire, il classe les projets par valeur créée pour un euro rare. Il faut ensuite vérifier les combinaisons, car un projet ne se coupe pas en morceaux.

:::point id=P6 type=nombre reponse="20" unite="%"
Exemple fictif. Un seul projet possible. C : $-100$ k€, puis $+130$ dans un an. D : $-400$ k€, puis $+490$ dans un an. À quel taux exigé leurs VAN sont-elles égales, en % ?
:::

:::point id=P7 type=nombre reponse="2.5" unite="années" tolerance="0.05"
Exemple fictif. Un projet coûte $240$ k€ et rapporte $100$, puis $80$, puis $120$ k€, chaque somme étalée sur son année. Quel est son délai de récupération, en années, au dixième ?
:::

## Comme en entretien {#S7}

On te donnera rarement tous les nombres. Commence par demander le taux exigé, puis si les projets s'excluent. Écris ensuite les flux avec leurs dates et leurs signes. Le calcul vient après, et une seule phrase suffit pour conclure.

:::exemple titre="Quarante pour cent, et pourtant non"
Exemple fictif. « Notre tableur affiche un TRI de $40$ %, et nous exigeons $8$ %. » Les flux sont $-400$, puis $+1\,000$, puis $-616$ k€.

--- solution ---
1. Les signes font moins, plus, moins : deux changements, le TRI n'est plus un juge fiable.
2. VAN à $8$ % : $-400 + 925{,}9 - 528{,}1 = -2{,}2$ k€. On refuse.
3. L'autre TRI vaut $10$ %. Le projet ne crée de la valeur qu'entre $10$ et $40$ %.
:::

Ici, les flux étaient donnés. Dans une vraie entreprise, personne ne te les tend : il faut les tirer d'un compte de résultat, d'un stock et d'un impôt. C'est le chapitre suivant.

:::resume
- Le taux exigé $k$ est ce que l'argent rapporterait ailleurs, au même risque.
- VAN : tous les flux ramenés à aujourd'hui, mise comprise. Positive : on accepte.
- Si l'on prête et emprunte au même taux, la VAN enrichit l'associé pressé comme l'associé patient.
- Un TRI annule la VAN. Il décide bien si l'argent sort d'abord, puis rentre, et si le projet est jugé seul.
- Plusieurs changements de signe : plusieurs TRI possibles, ou aucun. On revient à la VAN.
- Projets qui s'excluent : la plus grande VAN au taux exigé. La rallonge donne le taux de croisement.
- Le délai ignore la suite, l'indice ignore la taille. L'indice sert quand le budget est limité.
:::

:::references
- [bma-corporate-finance] couvre : la VAN, le TRI et ses pièges, les projets exclusifs et le budget limité ; ouvrage payant, en anglais.
- [vernimmen] couvre : la valeur, la VAN et le taux de rendement interne ; ouvrage payant, en français.
- [mit-15-401] couvre : la valeur actuelle, le coût d'opportunité du capital et les décisions d'investissement ; cours gratuit, en anglais.
:::
