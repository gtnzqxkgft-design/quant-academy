## Une dette qui bouge {#S1}

:::presentation
Givrance doit $10$ M€ et ne sait pas ce qu'elle paiera l'an prochain. Une banque lui propose un contrat étrange : échanger des intérêts contre d'autres intérêts, sans prêter un euro. En le lisant article par article, tu apprendras à chiffrer ce contrat, à dire ce qu'il protège, ce qu'il coûte, et le jour où il se retourne contre celui qui l'a signé.
:::

:::objectifs
- Dire qui paie quoi dans un swap de taux, et sur quel montant.
- Calculer un règlement net, avec la bonne durée et le bon signe.
- Démontrer qu'un swap change une dette variable en dette fixe.
- Chiffrer un swap après la signature, par le swap inverse.
- Repérer ce qui rend la protection incomplète.
:::

Dans tout le chapitre, les taux sont annuels, et les intérêts d'une période valent : montant $\times$ taux $\times$ durée en années.

:::definition id=def-variable titre="Le taux variable"
Un prêt à **taux variable** coûte une **référence** publique, relevée à dates fixes, plus une **marge** écrite dans le contrat. La référence bouge, la marge non.
:::

:::finance sans_donnees="ces taux changent chaque jour ouvré : aucune valeur n'est donnée, les taux du chapitre sont inventés"
Deux références en euros reviennent dans beaucoup de contrats. L'**Euribor** est publié pour cinq durées, d'une semaine à douze mois : un contrat précise laquelle il utilise. [emmi-euribor] L'**€STR** (*euro short-term rate*) est publié par la Banque centrale européenne et porte sur des prêts d'un jour à l'autre. [bce-estr] Avant de lire un prêt ou un swap, cherche ce nom et cette durée : deux contrats qui écrivent « taux variable » ne parlent pas forcément du même taux.
:::

:::definition id=def-swap titre="Le swap de taux"
Un **swap de taux** (*interest rate swap*) est un contrat de gré à gré, négocié à deux, qui échange deux séries d'intérêts, les **jambes** (*legs*), calculées sur un même **montant notionnel** (*notional*).

- Le **payeur du fixe** (*payer*) verse le taux fixe et reçoit la référence.
- Le **receveur du fixe** (*receiver*) reçoit le taux fixe et verse la référence.

Le notionnel sert à calculer. Il n'est pas versé.
:::

Le swap ne remplace pas le prêt. Les deux contrats vivent côte à côte, souvent avec deux banques différentes.

:::point id=P1 type=ensemble forme=numeros reponse="{1 ; 3 ; 4}"
Exemple fictif. Une clinique doit $12$ M€ à la référence plus $1{,}4$ %. Dans un swap de $12$ M€, elle paie $2{,}3$ % fixe. Quelles sommes sont dues, par l'un ou l'autre des contrats ? Donne les numéros.

1. La clinique doit au prêteur la référence plus $1{,}4$ %.
2. La banque du swap doit $12$ M€ à la clinique.
3. La clinique doit $2{,}3$ % à la banque du swap.
4. La banque du swap doit la référence à la clinique.
5. La banque du swap doit la marge de $1{,}4$ % à la clinique.
:::

## Deux jambes, un seul virement {#S2}

:::definition id=def-flux titre="Le règlement net"
$N$ est le notionnel, $f$ le taux fixe, $v$ la référence, $\tau$ (tau) la durée de la période en années : $1$, $0{,}5$ ou $0{,}25$. Les deux jambes tombent à la même date, et seule la différence est versée.

- Le payeur du fixe reçoit $N \times (v - f) \times \tau$.
- Le receveur du fixe reçoit $N \times (f - v) \times \tau$.

Un résultat négatif est une somme à payer.
:::

:::exemple titre="Un semestre sous le taux fixe"
Exemple fictif. Une brasserie est payeur du fixe, à $2{,}9$ %, dans un swap de $11$ M€ réglé tous les six mois. La référence a été relevée à $2{,}3$ %. Quel est le règlement ?

--- solution ---

1. Écart : $2{,}3 - 2{,}9 = -0{,}6$ %. Négatif : la brasserie paie.
2. $11\,000\,000 \times (-0{,}6\ \%) \times 0{,}5 = -33\,000$ €.
3. Un point de plus sur la référence changerait ce règlement de $55\,000$ €.
:::

:::definition id=def-releve titre="La date du relevé"
**Relever** la référence (*fixing*), c'est lire sa valeur à la date prévue par le contrat.

- Avec l'Euribor, l'usage est de relever au début de la période et de payer à la fin : le montant est connu d'avance.
- Avec un taux au jour le jour, comme l'€STR, on cumule les taux de chaque jour : le montant est connu à la fin.
:::

:::attention
Un taux est annuel, une période l'est rarement. Oublier la durée double un règlement semestriel et quadruple un règlement trimestriel.
:::

:::point id=P2 type=nombre reponse="-18000" unite="€"
Exemple fictif. Une société est **receveur** du fixe, à $2{,}6$ %, dans un swap de $9$ M€. La référence a été relevée à $3{,}4$ %. Le règlement couvre un trimestre. Combien reçoit-elle, en euros ? Si elle paie, mets un signe moins.
:::

## Changer sa dette sans la rembourser {#S3}

:::propriete id=prop-transformer titre="La référence s'annule"
Une dette coûte la référence $v$ plus une marge $s$. On lui ajoute un swap payeur du fixe $f$, de même montant, aux mêmes dates, sur la même référence et avec les mêmes clauses. Le coût total est alors $f + s$, quelle que soit la référence.
:::

:::demonstration de=prop-transformer
1. Le prêt coûte $v + s$.
2. Le swap fait payer $f$ et recevoir $v$ : il coûte $f - v$, un nombre négatif si la référence dépasse le taux fixe.
3. Total : $(v + s) + (f - v) = f + s$. Les conditions servent ici : sans même montant, mêmes dates et même référence, les deux $v$ ne seraient pas le même nombre d'euros.
:::

En sens inverse, une dette au taux fixe $a$, avec un swap receveur du fixe $f$, coûte $a - f + v$ : elle est devenue variable.

:::exemple titre="La brasserie face à une hausse"
Exemple fictif. La brasserie doit $11$ M€ à la référence plus $1{,}5$ %. Son swap de $11$ M€ lui fait payer $2{,}9$ % fixe. La référence passe à $4{,}3$ %. Combien paie-t-elle en tout sur l'année ?

--- solution ---

1. Au prêteur : $11\,000\,000 \times 5{,}8\ \% = 638\,000$ €.
2. Le swap rapporte $11\,000\,000 \times (4{,}3 - 2{,}9)\ \% = 154\,000$ €.
3. Total : $638\,000 - 154\,000 = 484\,000$ €, soit $2{,}9 + 1{,}5 = 4{,}4$ %.
:::

Le programme suit cette dette pour cinq références. La première colonne donne la référence, puis viennent la facture sans swap et la facture avec swap, en milliers d'euros.

:::python
```python
# taux en dixièmes de %
# 11 M€ : un dixième = 11 k€
s, f = 15, 29    # marge, fixe
for v in [10, 20, 30, 40, 50]:
    sans = 11 * (v + s)
    avec = 11 * (f + s)
    print(v / 10, sans, avec)
```

```sortie
1.0 275 484
2.0 385 484
3.0 495 484
4.0 605 484
5.0 715 484
```
:::

:::attention
Le swap ne fait pas baisser la facture, il la fixe. À $1$ %, la brasserie paie $209\,000$ € de plus qu'une rivale sans swap. Voilà ce qu'elle peut perdre : l'avantage d'une baisse. Dire ensuite « nous avons eu tort de signer » revient à juger avec un taux que personne ne connaissait.
:::

Un swap peut ne couvrir qu'une partie de la dette. Un point de hausse ne coûte alors que sur la partie sans swap.

:::point id=P3 type=nombre reponse="444000" unite="€"
Exemple fictif. La clinique doit $12$ M€ à la référence plus $1{,}4$ %. Son swap de $12$ M€ lui fait payer $2{,}3$ % fixe. La référence vaut $5$ %. Combien paie-t-elle en tout sur l'année, en euros ?
:::

## Gratuit à l'entrée, pas à la sortie {#S4}

:::definition id=def-valeur titre="La valeur de marché d'un swap"
À la signature, le taux fixe est choisi pour que le swap vaille zéro, à la marge de la banque près. Ensuite, sa **valeur de marché** (*mark-to-market*) est la somme que l'on recevrait, ou que l'on paierait, pour en sortir. Pour le payeur du fixe :

- le taux des swaps neufs monte : valeur positive ;
- il baisse : valeur négative.
:::

Pour la chiffrer, on ajoute par la pensée le **swap inverse**, au taux du marché. La référence s'annule, et il reste un écart fixe à chaque règlement. On ramène ces écarts à aujourd'hui.

:::exemple titre="La brasserie veut sortir"
Exemple fictif. Il reste deux règlements annuels à la brasserie, le premier dans un an. Elle paie $2{,}9$ % sur $11$ M€. Les swaps neufs se signent à $3{,}4$ %, et l'on actualise à ce taux.

--- solution ---

1. Écart avec le marché : $3{,}4 - 2{,}9 = 0{,}5$ %, soit $55\,000$ € par an en sa faveur.
2. $\frac{1}{1{,}034} + \frac{1}{1{,}034^2} \approx 1{,}9024$.
3. Valeur : $55\,000 \times 1{,}9024 \approx 105\,000$ €. À $2{,}4$ %, l'écart aurait été contre elle, et sortir lui aurait coûté environ $106\,000$ €.
:::

Une autre méthode compare le swap à deux obligations, l'une fixe, l'autre variable. Elle viendra dans un prochain module.

:::definition id=def-limites titre="Quand la protection est exacte"
La référence ne s'annule que si le prêt et le swap ont :

- le même montant, à chaque date ;
- les mêmes dates, du premier au dernier règlement ;
- la même référence, relevée le même jour ;
- les mêmes clauses, par exemple un **plancher** : une référence négative comptée pour zéro.

Pour une dette remboursée peu à peu, il faut un **swap amortissable** (*amortising swap*), dont le notionnel suit le calendrier.
:::

Quand le swap est plus gros que la dette, la partie en trop ne protège rien : c'est un pari contre une baisse des taux.

:::attention
Si la banque du swap fait faillite, le notionnel n'est pas perdu, puisqu'il n'a pas été versé. On perd au plus ce qu'il faudrait payer pour refaire le même contrat ailleurs : le **coût de remplacement**. Il est nul si le swap avait une valeur négative.
:::

:::point id=P4 type=nombre reponse="161000" tolerance="500" unite="€"
Exemple fictif. La clinique paie $2{,}3$ % fixe dans son swap de $12$ M€. Il reste deux règlements annuels, le premier dans un an. Les swaps neufs se signent à $3{,}0$ %, et l'on actualise à ce taux : $\frac{1}{1{,}03} + \frac{1}{1{,}03^2} \approx 1{,}9135$. Que vaut ce swap pour elle, en euros, avec son signe ? Arrondis au millier.
:::

:::point id=P5 type=nombre reponse="40000" unite="€"
Exemple fictif. La clinique a remboursé une partie de sa dette : il en reste $7$ M€. Son swap porte toujours sur $12$ M€, à $2{,}3$ % fixe. La référence vaut $1{,}5$ %. Combien coûte sur l'année la partie du swap sans dette en face, en euros ?
:::

## Comme en entretien {#S5}

Devant un swap, trois réflexes : dessiner les flèches, chercher ce qui s'annule, puis demander ce qui empêcherait l'annulation.

:::exemple titre="« Un swap, est-ce gratuit ? »"
Exemple fictif. Une question courte, et un piège : répondre oui, ou répondre non.

--- solution ---

1. **Comment y penser.** Sépare trois moments. À l'entrée, rien n'est versé, mais la banque a glissé sa marge dans le taux. Pendant la vie du contrat, on paie si la référence est sous le taux fixe. À la sortie, on paie si les taux ont baissé.
2. **À voix haute.** « Il n'y a pas de prime à payer, donc il paraît gratuit. En réalité, je renonce au bénéfice d'une baisse, et je peux devoir une grosse somme si je sors trop tôt. »
:::

:::resume
- Un swap échange deux séries d'intérêts sur un notionnel qui n'est pas versé.
- Le payeur du fixe reçoit $N \times (v - f) \times \tau$. Une seule somme change de main.
- Dette à $v + s$ et swap payeur de $f$ : coût $f + s$, si montants, dates, référence et clauses sont les mêmes.
- Un swap ne réduit pas la facture, il la fixe. Il coûte quand les taux baissent.
- Il vaut zéro à la signature, à la marge près. Ensuite, on le chiffre avec le swap inverse.
- Swap plus gros que la dette : la partie en trop est un pari.
:::

:::references
- [hull-options] couvre : les swaps de taux, leurs flux et leur valeur, en anglais.
- [mit-15-401] couvre : les contrats à terme et leurs usages, en anglais.
- [emmi-euribor] couvre : la définition de l'Euribor et ses cinq durées.
- [bce-estr] couvre : la définition de l'€STR, le taux au jour le jour.
:::
