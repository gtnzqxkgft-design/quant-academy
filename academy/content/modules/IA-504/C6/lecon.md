## La machine ou le service {#S1}

:::presentation
Une machine se paie à l'heure, un service se paie au jeton. Pour choisir, il faut une unité commune. Tu apprends à passer du débit au coût, à compter les heures vides, à trouver les volumes où le choix change, puis à chiffrer ce que le client reçoit : une réponse juste. Tous les prix de ce chapitre sont inventés.
:::

:::objectifs
- Passer du débit au coût par million de jetons.
- Corriger ce coût par l'usage réel.
- Comparer louer, acheter et appeler un service.
- Chiffrer une réponse juste, relecture comprise.
:::

## Du débit au coût {#S2}

:::definition id=def-cout titre="Coût du million, à plein"
Une machine coûte $h$ euros l'heure et écrit $d$ jetons par seconde, sans pause. En une heure, elle écrit $3600\,d$ jetons. Un million de jetons coûte donc $\frac{h}{3600\,d} \times 10^6$ euros.
:::

Le débit dépend de la taille du lot. Si un pas dure $f$, plus $g$ par demande, un lot de $b$ demandes occupe la machine $\frac{f + g\,b}{b} = \frac{f}{b} + g$ par jeton. La part fixe $f$ se partage. La part $g$ ne se partage pas : c'est le plancher du coût.

Le lot ne peut pas grandir librement. Chaque lecteur reçoit un jeton par pas, et un pas plus long le fait attendre. On cherche donc le plus grand lot qui respecte l'attente permise.

:::point id=P1 type=nombre reponse="2" unite="€"
Une machine coûte 7,2 € l'heure et écrit 1 000 jetons par seconde, sans pause. Combien coûte un million de jetons ?
:::

:::attention
Moins de mémoire ne veut pas dire moins cher. Des poids à 8 bits prennent moins de place. Le coût baisse si cette place permet une machine moins chère ou un débit plus grand, et cela se mesure.
:::

## Payer les heures vides {#S3}

:::propriete id=prop-usage titre="Le coût à l'usage moyen"
À plein, le million coûte $c$. Sur plusieurs jours payés au même prix, le coût réel du million vaut $c / m$, où $m$ est l'usage moyen. La moyenne des coûts de chaque jour est plus grande, dès que l'usage varie.
:::

:::demonstration de=prop-usage
Prenons deux jours, d'usages $u$ et $v$. Une journée pleine écrit $N$ millions et coûte $cN$ euros. La dépense des deux jours vaut $2cN$, et les jetons écrits $(u + v)N$. Le coût réel vaut donc $\frac{2c}{u + v} = \frac{c}{m}$, avec $m = \frac{u + v}{2}$.

La moyenne des deux coûts vaut $\frac{1}{2}\left(\frac{c}{u} + \frac{c}{v}\right) = \frac{c(u + v)}{2uv}$. L'écart entre les deux vaut $c\,\frac{(u + v)^2 - 4uv}{2uv(u + v)} = c\,\frac{(u - v)^2}{2uv(u + v)}$. Il est positif, et nul seulement si $u = v$.
:::

:::point id=P2 type=nombre reponse="5" unite="€"
À plein, le million coûte 2 €. La machine est occupée 40 % du temps, et payée tout le temps. Combien coûte vraiment le million ?
:::

:::attention
Doubler le débit ne divise pas toujours le coût par deux. Si la demande ne bouge pas, on écrit autant de jetons pour le même loyer. Le gain n'arrive que si l'on loue moins de machines, ou une plus petite.
:::

## Louer, acheter, appeler {#S4}

:::methode titre="Trouver un seuil"
1. Écris la dépense de chaque solution pour un volume $x$, en millions par mois.
2. Écris qu'elles sont égales, et résous.
3. Vérifie que la machine peut écrire ce volume. Sinon, compte une machine de plus, et recommence.
4. Refais le calcul avec un volume deux fois plus petit.
:::

La troisième étape est souvent oubliée. Ce programme compare une machine à 2 000 € par mois, limitée à 1 000 millions de jetons, et un service à 2,5 € le million.

:::python
```python
import math

for v in [400, 900, 1200, 1800]:
    n = math.ceil(v / 1000)
    louer = n * 2000
    appel = v * 2.5
    print(v, louer, appel)
```
:::

À 400 millions, le service gagne : 1 000 € contre 2 000 €. À 900, la location gagne de 250 €. À 1 200, il faut deux machines, et le service gagne de nouveau : 3 000 € contre 4 000 €. À 1 800, la location reprend l'avantage. Il n'y a donc pas un seuil, mais plusieurs.

Pour un achat, on compare des mois : le prix d'achat, divisé par ce que l'on économise chaque mois. La machine doit rester utile plus longtemps que ce délai.

:::point id=P3 type=nombre reponse="1500"
Louer coûte 3 000 € par mois, plus 0,5 € d'énergie par million. Le service coûte 2,5 € par million. À combien de millions par mois les deux factures sont-elles égales ?
:::

## Le coût d'une réponse juste {#S5}

:::propriete id=prop-essais titre="Recommencer ne change pas le coût par réussite"
Un essai coûte $c$, vérification comprise, et réussit avec la chance $p$. On recommence jusqu'au premier succès, avec $k$ essais au plus. Si les essais sont indépendants, la dépense moyenne divisée par la chance de réussir vaut $c / p$, quel que soit $k$.
:::

:::demonstration de=prop-essais
Posons $q = 1 - p$. Le premier essai est payé à coup sûr. Le deuxième l'est si le premier a raté, avec la chance $q$. Le troisième, avec la chance $q^2$. La dépense moyenne vaut $c(1 + q + \dots + q^{k-1}) = c\,\frac{1 - q^k}{1 - q} = c\,\frac{1 - q^k}{p}$.

On échoue si les $k$ essais ratent, avec la chance $q^k$. La chance de réussir vaut donc $1 - q^k$. En divisant, ce facteur disparaît : il reste $c / p$.
:::

:::exemple titre="Quand la règle échoue"
Un essai coûte 0,10 €. La moitié des questions sont faciles et réussissent à chaque fois. L'autre moitié échoue à chaque fois. Le taux de réussite est de 50 %. Combien coûte une réponse juste, avec trois essais au plus ?

--- solution ---

La règle annonce $0{,}10 / 0{,}5 = 0{,}20$ €. Prends une question de chaque sorte. La facile coûte 0,10 €. La difficile coûte trois essais, soit 0,30 €. On a dépensé 0,40 € pour une seule réponse juste : le double. Les essais ne sont pas indépendants, car la même question échoue encore. Ici, mieux vaut un seul essai, puis passer la main à un humain.
:::

:::point id=P4 type=nombre reponse="0.05" unite="€"
Un essai coûte 0,03 €, relecture comprise. 60 % des réponses sont justes, les autres sont jetées. Combien coûte une réponse juste ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il quitter notre fournisseur ? »"
Une entreprise écrit 600 millions de jetons par mois, à 3 € le million. Une machine se loue 1 500 € par mois, énergie comprise, et peut en écrire 2 000 millions. Que conseilles-tu ?

--- solution ---

**Le raisonnement.** Le service coûte 1 800 €, la machine 1 500 €. Le seuil est à 500 millions, et l'on est juste au-dessus. L'usage serait de 30 %, ce qui laisse de la place pour les pics, à vérifier heure par heure. Mais il faut quelqu'un pour surveiller la machine, et une solution si elle tombe en panne. Avec 300 € d'écart par mois, quelques heures de travail suffisent à effacer le gain.

**En deux phrases.** « Sur le papier, louer économise 300 € par mois, moins que le travail que cela demande sans doute. Je reste chez le fournisseur, et je refais le calcul si le volume double. »
:::

## Récapitulatif {#S7}

:::resume
- À plein : prix de l'heure, divisé par les millions écrits en une heure.
- Un lot plus grand baisse le coût, jusqu'à un plancher.
- Coût réel : coût à plein, divisé par l'usage moyen.
- Un seuil se vérifie avec la capacité.
- Le chiffre utile : le coût d'une réponse juste.
:::

:::references
- [arxiv-int8] couvre : 99,9 % des dimensions à 8 bits, sans perte mesurée. Rien sur les coûts. En anglais.
:::
