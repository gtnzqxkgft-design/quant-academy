## L'apprenti et le maître {#S1}

:::presentation
Un grand modèle écrit un jeton par passage, et chaque passage relit tous ses poids. Un petit modèle peut deviner la suite, que le grand vérifie d'un coup : c'est le décodage spéculatif. Tu apprends à calculer ce qu'il rapporte, à garder le même texte en loi, et à voir quand il ralentit tout. Les durées et les taux de ce chapitre sont inventés.
:::

:::objectifs
- Calculer le nombre moyen de jetons acceptés et de jetons écrits par tour.
- Expliquer pourquoi le texte garde la loi du grand modèle.
- Passer du nombre de jetons au gain de vitesse.
- Dire quand l'astuce ralentit tout.
:::

## Combien de jetons passent {#S2}

:::definition id=def-tour titre="Un tour"
Le petit modèle propose $k$ jetons, un par un. Le grand les relit en un seul passage. On garde les propositions jusqu'au premier refus, puis on ajoute un jeton du grand. Un tour écrit donc les jetons acceptés, plus un.
:::

:::propriete id=prop-moyenne titre="La moyenne par tour"
Si chaque proposition passe avec une chance $a < 1$ quand les précédentes sont passées, le nombre moyen d'acceptés vaut $a + a^2 + \dots + a^k$. Le nombre moyen de jetons écrits vaut $S = \frac{1 - a^{k+1}}{1 - a}$.
:::

:::demonstration de=prop-moyenne
La proposition de rang $i$ est gardée si les $i$ premières passent, donc avec une chance $a^i$. Elle ajoute alors un jeton : en moyenne, elle en ajoute $a^i$. On additionne les rangs, puis le jeton du grand : $S = 1 + a + \dots + a^k$. En multipliant par $a$, on obtient $aS = a + a^2 + \dots + a^{k+1}$. La différence vaut $S - aS = 1 - a^{k+1}$, et l'on divise par $1 - a$.
:::

:::attention
La formule suppose la même chance partout. Si un tour sur deux accepte quatre propositions et l'autre aucune, on en garde 2 par tour. La formule, avec la moyenne 0,5, annonce 0,94.
:::

:::point id=P1 type=nombre reponse="0.39"
Le petit propose 2 jetons. Chacun passe avec une chance de 0,3, si le précédent est passé. Combien d'acceptés par tour, en moyenne ?
:::

## Refuser sans changer le texte {#S3}

À une place donnée, le grand donne au jeton $x$ la chance $p(x)$, et le petit la chance $q(x)$.

:::methode titre="Accepter ou remplacer"
1. Le petit tire un jeton $x$ selon $q$.
2. On l'accepte avec la chance $p(x) / q(x)$, plafonnée à 1.
3. En cas de refus, on tire un autre jeton selon ce qui manque : $p(y) - q(y)$ quand c'est positif, zéro sinon, le tout ramené à un total de 1.
4. Si toutes les propositions passent, on tire le jeton de plus directement selon $p$, à la place suivante.
:::

:::propriete id=prop-loi titre="La loi du grand est conservée"
Avec cette méthode, chaque jeton $x$ sort avec la chance $p(x)$. Une proposition passe avec la chance $\beta$, la somme des $\min(p(x), q(x))$ sur tous les jetons.
:::

:::demonstration de=prop-loi
Le jeton $x$ est proposé puis accepté avec la chance $q(x) \times \min(1, p(x)/q(x)) = \min(p(x), q(x))$. En additionnant, une proposition passe avec la chance $\beta$, et elle est refusée avec la chance $1 - \beta$.

Ce qui manque au jeton $x$ vaut $p(x) - \min(p(x), q(x))$. La somme de ces manques vaut $1 - \beta$. Après un refus, $x$ est donc tiré avec la chance $\frac{p(x) - \min(p(x), q(x))}{1 - \beta}$.

Au total, $x$ sort avec la chance $\min(p(x), q(x)) + (1 - \beta) \times \frac{p(x) - \min(p(x), q(x))}{1 - \beta} = p(x)$. Si $\beta = 1$, il n'y a pas de refus, et les deux lois sont les mêmes.

À chaque place, $p$ et $q$ sont calculées sachant le texte déjà gardé. Chaque jeton sort donc selon la loi du grand, sachant ce qui précède. En multipliant ces chances place après place, on obtient la loi du grand pour le texte entier.
:::

:::attention
Après un refus, tirer simplement selon le grand change la loi. Avec un grand à 0,5 et 0,5, et un petit à 0,8 et 0,2, le second jeton sort avec 0,35 au lieu de 0,5.
:::

:::point id=P2 type=nombre reponse="0.7" forme=probabilite
Pour un jeton, le grand donne 0,35 et le petit 0,5. Avec quelle chance l'accepte-t-on ?
:::

## Le temps par jeton {#S4}

Avec peu de demandes, le grand passe surtout son temps à lire ses poids. Relire $k + 1$ places coûte alors presque autant qu'une seule.

:::methode titre="Calculer le gain"
1. La durée du tour : $k$ fois le temps du petit, plus un passage du grand.
2. Le temps par jeton : cette durée, divisée par $S$.
3. Le gain : le temps du grand seul, divisé par ce temps par jeton.
:::

Même avec un petit gratuit et des propositions sans fin, le gain ne dépasse pas $\frac{1}{1 - a}$ : 10 pour $a = 0{,}9$, mais seulement 2 pour $a = 0{,}5$.

:::point id=P3 type=nombre reponse="12.5" unite="ms"
Le petit met 2 ms par proposition et en fait 5. Le grand relit en 40 ms. Un tour écrit 4 jetons en moyenne. Combien de ms par jeton ?
:::

## Quand l'astuce ralentit {#S5}

:::propriete id=prop-seuil titre="Le taux à dépasser"
Soit $c$ le temps d'une proposition, divisé par celui d'un passage du grand. Si la relecture n'ajoute pas de temps, l'astuce peut gagner seulement si $a > c$. Si $a \le c$, aucun nombre de propositions ne fait gagner.
:::

:::demonstration de=prop-seuil
Un tour dure $1 + kc$ passages du grand. Le grand seul écrirait $1 + kc$ jetons dans ce temps, en moyenne. Le tour en écrit $1 + a + \dots + a^k$, donc au plus $1 + ka$, car chaque puissance de $a$ ne dépasse pas $a$. Si $a \le c$, alors $1 + ka \le 1 + kc$ : on ne gagne rien. Si $a > c$, une seule proposition suffit pour gagner, car $1 + a > 1 + c$.
:::

Ce programme calcule le gain pour un petit à 4 ms et un grand à 40 ms.

:::python
```python
def gain(a, k, t, g):
    n = 1
    for i in range(1, k + 1):
        n = n + a ** i
    return n * g / (k * t + g)

for a in [0.8, 0.5, 0.1]:
    print('chance de passer', a)
    for k in [1, 4, 8]:
        x = gain(a, k, 4, 40)
        print('  ', k, f'{x:.2f}')
```
:::

Avec 0,8, le gain monte à 2,40 pour 4 propositions, et reste à 2,40 pour 8. Avec 0,5, il vaut 1,38 pour 4 propositions, puis retombe à 1,11 pour 8. Avec 0,1, la chance de passer égale le prix d'une proposition : le gain vaut 1,00 avec une proposition, et 0,62 avec 8.

:::attention
Sur un serveur plein, limité par les calculs, chaque place à relire coûte du temps. Une proposition coûte alors son écriture et sa relecture, et le taux à dépasser monte d'autant.
:::

:::point id=P4 type=nombre reponse="12" unite="%"
Une proposition coûte 3 ms, un passage du grand 25 ms. La relecture n'ajoute rien. Quel taux d'acceptation faut-il dépasser, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« L'astuce marche la nuit, pas à midi »"
Le gain mesuré vaut 2 la nuit. À midi, le service est plus lent qu'avec le grand seul. Que s'est-il passé ?

--- solution ---

On raisonne sur ce qui change entre la nuit et midi. Le petit modèle et la règle sont les mêmes. La charge, elle, a changé. La nuit, le grand attend la mémoire : la relecture est presque gratuite. À midi, les calculs limitent : chaque proposition refusée prend la place d'un travail utile. Il faut aussi vérifier que les textes de midi ne sont pas plus difficiles à deviner.

En deux phrases : « La relecture n'est presque gratuite que si le processeur attendait la mémoire. Je mesure le taux d'acceptation et la durée d'un tour à midi, puis je propose moins de jetons, ou aucun, quand la charge monte. »
:::

## Récapitulatif {#S7}

:::resume
- Un tour écrit les acceptés, plus un jeton du grand.
- La proposition de rang $i$ sert avec une chance $a^i$.
- Accepter avec $p/q$ plafonné à 1, puis tirer dans ce qui manque, garde la loi.
- Le gain compte aussi le temps du petit.
- L'astuce ralentit si le taux est trop bas, ou la relecture trop chère.
:::

:::references
- [arxiv-attention] couvre : le modèle qui traite toutes les places d'un texte en un passage, ce qui permet la relecture. Page non ouverte, à vérifier. En anglais.
:::
