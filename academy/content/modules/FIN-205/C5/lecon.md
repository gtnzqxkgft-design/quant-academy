## Deux chemins, un prix {#S1}

:::presentation
Un écran, quatre prix, un menteur. Tu n'as aucun avis sur le cours de l'action, et tu n'en auras pas besoin. Pendant une journée d'essai à côté de Maud, tu vas apprendre à voir deux montages qui finissent pareil, à retrouver un prix effacé, puis à encaisser l'écart quand l'un des prix se trompe. Et, plus difficile : à reconnaître les fois où il n'y a rien à ramasser.
:::

:::objectifs
- Dire si un montage est un arbitrage, et pourquoi deux montages jumeaux ont le même prix.
- Démontrer la parité call-put et l'utiliser pour retrouver un prix, un cours ou un taux.
- Construire les quatre ordres qui gagnent quand la parité est violée, et vérifier qu'ils ne doivent plus rien à la fin.
- Trouver le prix minimal et le prix maximal d'une option, sans aucun modèle.
- Reconnaître les cas où l'écart s'explique : dividende, frais, options mal assorties, ordres en retard.
:::

Dans tout le chapitre, sauf mention contraire, on prête et on emprunte au même taux annuel composé $r$, on peut vendre une action empruntée, et on ignore les frais, les impôts et les dividendes. Les options sont européennes.

:::definition id=def-arbitrage titre="Arbitrage et loi du prix unique"
Un **arbitrage** est un montage qui remplit trois conditions :

- il ne demande aucune mise aujourd'hui ;
- il ne perd dans aucun cas ensuite ;
- il rapporte quelque chose, aujourd'hui ou dans un cas au moins.

**Loi du prix unique** (*law of one price*) : s'il n'existe aucun arbitrage, deux montages qui paient la même chose à la même date, dans tous les cas, ont le même prix aujourd'hui.
:::

Pourquoi ? Si l'un des deux coûtait plus cher, on le vendrait, on achèterait l'autre et on garderait la différence. À la fin, ce que l'un paie couvre exactement ce que l'autre doit. Ce serait un arbitrage.

Dans la suite, $\mathrm{VA}(X) = \frac{X}{(1+r)^T}$ est la somme à placer aujourd'hui pour avoir $X$ euros dans $T$ années.

:::exemple titre="Deux billets, un placement"
Exemple fictif. Dans un an, un billet paie $84$ € si une action a monté, un autre paie $84$ € si elle n'a pas monté. Ils coûtent $46$ € et $35{,}50$ €. Le taux est de $5$ %. Que faire ?

--- solution ---

1. La paire paie $84$ € dans tous les cas, comme un placement de $84 / 1{,}05 = 80$ €.
2. Elle coûte $46 + 35{,}50 = 81{,}50$ € : elle est trop chère.
3. On vend les deux billets, on place $80$ €, on garde $1{,}50$ €. Dans un an, le placement paie le billet gagnant.
:::

:::attention
La même somme ne suffit pas : il faut la même somme **dans les mêmes cas**. Un billet qui paie à la hausse et un billet qui paie à la baisse ne sont pas des jumeaux, et l'écart entre leurs prix n'est pas une erreur.
:::

:::point id=P1 type=nombre reponse="22.50" unite="€"
Exemple fictif. Dans un an, le billet A paie $63$ € si l'action a monté, le billet B paie $63$ € si elle n'a pas monté. A cote $37{,}50$ €, le taux est de $5$ % par an. Quel prix du billet B, en euros, ne laisse aucun arbitrage ?
:::

## Les jumeaux {#S2}

:::propriete id=prop-parite titre="La parité call-put"
Un call et un put **européens** portent sur la même action sans dividende, avec le même prix d'exercice $K$ et la même échéance $T$. S'il n'y a pas d'arbitrage :
$$S_0 + P = C + \mathrm{VA}(K),$$
ou encore
$$C - P = S_0 - \mathrm{VA}(K).$$
C'est la **parité call-put** (*put-call parity*).
:::

:::demonstration de=prop-parite
On compare deux montages.

- Montage A : une action et un put. Il coûte $S_0 + P$.
- Montage B : un call et $\mathrm{VA}(K)$ placés. Il coûte $C + \mathrm{VA}(K)$. À l'échéance, le placement est devenu $K$.

Regardons ce qu'ils valent à l'échéance.

- Si $S_T \geq K$ : A vaut $S_T + 0$. B vaut $(S_T - K) + K$. Les deux valent $S_T$.
- Si $S_T < K$ : A vaut $S_T + (K - S_T)$. B vaut $0 + K$. Les deux valent $K$.

A et B valent autant dans tous les cas. D'après la loi du prix unique, ils ont le même prix : $S_0 + P = C + \mathrm{VA}(K)$. On retire $P$ et $\mathrm{VA}(K)$ des deux côtés pour obtenir la seconde forme.
:::

Le cours futur n'apparaît nulle part, et aucune chance de hausse non plus. La parité ne dit pas si le call est cher : elle dit combien il coûte **de plus que le put**.

:::exemple titre="Même prix, et pourtant"
Exemple fictif. Une action cote $90$ €. Un call et un put à un an ont le même prix d'exercice, $92{,}70$ €. Le taux est de $3$ %. Laquelle des deux options coûte le plus cher ?

--- solution ---

1. $\mathrm{VA}(K) = 92{,}70 / 1{,}03 = 90$ €.
2. $C - P = 90 - 90 = 0$ €.
3. Elles ont le même prix. Le prix d'exercice est au-dessus du cours, mais on ne le paiera que dans un an.
:::

:::point id=P2 type=nombre reponse="4" unite="€"
Exemple fictif. Une action sans dividende cote $84$ €. Un call et un put européens à un an ont un prix d'exercice de $84$ €. Le taux est de $5$ % par an. Combien le call coûte-t-il de plus que le put, en euros ?
:::

## Le prix qui manque, le prix qui ment {#S3}

:::methode titre="Retrouver ce qui manque"
1. Écrire les deux montages : action et put d'un côté, call et placement de l'autre.
2. Calculer celui dont tous les prix sont connus.
3. Égaler, puis isoler l'inconnue : le put, le call, le cours, ou la somme placée.
4. Si l'on cherche le taux : $1 + r = \left(\dfrac{K}{\mathrm{VA}(K)}\right)^{1/T}$.
:::

:::exemple titre="Le taux caché dans un écran"
Exemple fictif. Une action cote $65$ €. Un call et un put de prix d'exercice $65{,}10$ €, à un an, cotent $6{,}20$ € et $3{,}20$ €. Quel taux ces prix contiennent-ils ?

--- solution ---

1. Somme placée : $S_0 + P - C = 65 + 3{,}20 - 6{,}20 = 62$ €.
2. $65{,}10 / 62 = 1{,}05$.
3. Le taux est de $5$ % par an.
:::

:::methode titre="Quatre ordres quand la parité est violée"
1. Calculer le prix des deux montages.
2. Vendre le plus cher, acheter l'autre. Acheter « un placement », c'est placer ; le vendre, c'est emprunter.
3. Vérifier la fin : si $S_T \geq K$, puis si $S_T < K$, le total doit faire $0$.
4. Envoyer les quatre ordres ensemble.
:::

:::exemple titre="Un put trop bon marché"
Exemple fictif. Action à $70$ €, call et put de prix d'exercice $72{,}80$ € à un an, à $6{,}10$ € et $5{,}50$ €. Taux de $4$ %. Que fait-on ?

--- solution ---

1. $\mathrm{VA}(K) = 72{,}80 / 1{,}04 = 70$ €. Action et put : $75{,}50$ €. Call et placement : $76{,}10$ €.
2. On achète l'action et le put, on vend le call, on emprunte $70$ € : $6{,}10 + 70 - 70 - 5{,}50 = 0{,}60$ € aujourd'hui.
3. Si $S_T \geq K$ : le call vendu prend l'action et paie $72{,}80$ €, qui remboursent la banque. Si $S_T < K$ : le put vend l'action $72{,}80$ €, et la banque est remboursée aussi. Total : $0$ € dans les deux cas.
:::

:::python
```python
def ecart(s, k, call, put, r, t=1):
    a = s + put
    b = call + k / (1 + r) ** t
    return round(a - b, 2)

print(ecart(70, 72.8, 6.1, 5.5, 0.04))
print(ecart(90, 92.7, 4.5, 4.5, 0.03))
```

```sortie
-0.6
0.0
```
:::

Un écart positif : on vend l'action et le put. Un écart négatif : on les achète. Un écart nul : rien à faire.

:::point id=P3 type=nombre reponse="4.40" unite="€"
Exemple fictif. Une action sans dividende cote $43$ €. Un call européen de prix d'exercice $44{,}10$ €, à **deux ans**, cote $7{,}40$ €. Le taux est de $5$ % par an, composé. Quel est le prix du put de même prix d'exercice et de même échéance, en euros ?
:::

:::point id=P4 type=nombre reponse="0.90" unite="€"
Exemple fictif. Une action sans dividende cote $68$ €. Un call et un put européens de prix d'exercice $65{,}52$ €, à un an, cotent $9{,}20$ € et $5{,}10$ €. Le taux est de $4$ % par an. Dans le bon sens, combien peut-on encaisser aujourd'hui, par action, sans rien devoir à l'échéance, en euros ?
:::

## Les murs {#S4}

:::propriete id=prop-bornes titre="Les bornes du prix d'une option européenne"
L'action ne verse pas de dividende avant l'échéance. S'il n'y a pas d'arbitrage :
$$\max(S_0 - \mathrm{VA}(K) ; 0) \leq C \leq S_0,$$
$$\max(\mathrm{VA}(K) - S_0 ; 0) \leq P \leq \mathrm{VA}(K).$$
:::

:::demonstration de=prop-bornes
Pour le call, trois arguments séparés.

- **$C \geq 0$.** Un call ne coûte rien à celui qui le détient : s'il est inutile, on l'oublie. Si $C < 0$, on serait payé pour le prendre, sans rien devoir ensuite.
- **$C \leq S_0$.** Si $C > S_0$, on vend le call et on achète l'action : il reste $C - S_0 > 0$ aujourd'hui. À l'échéance, soit on livre l'action et on reçoit $K$, soit on garde l'action. On ne doit rien.
- **$C \geq S_0 - \mathrm{VA}(K)$.** Si $C < S_0 - \mathrm{VA}(K)$, on achète le call, on vend une action empruntée et on place $\mathrm{VA}(K)$ : il reste $S_0 - C - \mathrm{VA}(K) > 0$ aujourd'hui. À l'échéance, le placement vaut $K$. Si $S_T \geq K$, on exerce le call, on paie $K$ et on rend l'action : il reste $0$. Si $S_T < K$, on achète l'action en Bourse et on la rend : il reste $K - S_T > 0$.

Dans chaque cas, un prix hors des bornes donne un arbitrage. Il n'y en a pas : les trois inégalités sont vraies.

Pour le put, même méthode. $P \geq 0$ : c'est un droit. $P \leq \mathrm{VA}(K)$ : sinon, on vend le put et on place $\mathrm{VA}(K)$, qui paiera $K$, le maximum possible. $P \geq \mathrm{VA}(K) - S_0$ : sinon, on emprunte $\mathrm{VA}(K)$, on achète l'action et le put ; à l'échéance, ils valent au moins $K$, la dette.
:::

Un **put** européen peut donc valoir moins que ce qu'il rapporterait s'il s'exerçait maintenant : son plancher est $\mathrm{VA}(K) - S_0$, plus bas que $K - S_0$. Sa valeur temps est alors négative. Pour un call sans dividende, cela n'arrive pas : son plancher $S_0 - \mathrm{VA}(K)$ dépasse $S_0 - K$ dès que le taux est positif.

:::exemple titre="Entre quels murs ?"
Exemple fictif. Une action cote $80$ €, le taux est de $5$ %. Entre quelles valeurs se trouvent un call et un put de prix d'exercice $73{,}50$ €, à un an ?

--- solution ---

1. $\mathrm{VA}(K) = 73{,}50 / 1{,}05 = 70$ €.
2. Call : au moins $80 - 70 = 10$ €, au plus $80$ €.
3. Put : $70 - 80$ est négatif, donc au moins $0$ €, et au plus $70$ €.
:::

:::point id=P5 type=nombre reponse="5.50" unite="€"
Exemple fictif. Une action sans dividende cote $58$ €. Le taux est de $4$ % par an. En dessous de quel prix, en euros, un call européen à un an de prix d'exercice $54{,}60$ € offrirait-il un arbitrage ?
:::

## Quand l'arbitrage n'en est pas un {#S5}

:::definition id=def-dividende titre="La parité avec un dividende"
Celui qui détient l'action touche les dividendes. Le porteur du call, non. Si $D$ est la valeur actuelle des dividendes versés avant l'échéance :
$$C - P = S_0 - D - \mathrm{VA}(K).$$
:::

L'égalité se lit dans les deux sens : elle donne l'écart entre les options quand on connaît le dividende, ou le dividende attendu quand on connaît les prix.

:::methode titre="Avant de crier à l'arbitrage"
1. Même action, même prix d'exercice, même échéance ?
2. Options européennes ? Une option américaine peut être exercée en route, et la comparaison à l'échéance ne suffit plus. Ce cas a sa place dans un prochain module.
3. Un dividende avant l'échéance ?
4. Des prix relevés au même instant, et sur lesquels on peut vraiment traiter ?
5. Des frais inférieurs à l'écart, pour les quatre opérations ?
:::

:::finance sans_donnees="exemple fictif : un écart de parité mangé par les frais et par un ordre en retard"
Exemple fictif. L'écran promet $0{,}80$ € par action. Quatre opérations à $0{,}25$ € coûtent $1$ € : le cadeau est devenu une perte de $0{,}20$ €. Et si le call prend $1{,}10$ € avant que l'ordre d'achat ne passe, il manque $0{,}30$ €, sans même compter les frais. « Sans risque » suppose des ordres exécutés ensemble, aux prix affichés. C'est pourquoi ces écarts, quand ils existent, sont petits, brefs, et ramassés par ceux qui paient le moins de frais.
:::

:::point id=P6 type=nombre reponse="0.30" unite="€"
Exemple fictif. Une action sans dividende cote $61$ €. Un call et un put européens de prix d'exercice $63$ €, à un an, cotent $4{,}90$ € et $5{,}60$ €. Le taux est de $5$ % par an. Chacune des quatre opérations coûte $0{,}35$ € de frais. Dans le bon sens, que reste-t-il aujourd'hui, par action, en euros ?
:::

## Comme en entretien {#S6}

Trois réflexes. Devant un prix d'option : quel est son jumeau ? Devant un écart : qu'est-ce qui rend les deux montages différents ? Devant un « gain sûr » : combien dois-je dans le pire des cas ?

:::exemple titre="« Une action à 40 €. Un call et un put 42 à un an ont le même prix. Que sais-tu ? »"
Exemple fictif. L'action ne verse pas de dividende, les options sont européennes.

--- solution ---

1. **Comment y penser.** Même prix : $C - P = 0$, donc $\mathrm{VA}(K) = S_0 = 40$ €. Or $42 / 40 = 1{,}05$.
2. **À voix haute.** « Je connais le taux du marché à un an : cinq pour cent. Et je sais que quarante-deux euros est le prix à terme de l'action, puisque c'est là que le call et le put se valent. »
:::

:::resume
- Arbitrage : aucune mise, aucune perte possible, un gain quelque part.
- Deux montages qui paient pareil dans tous les cas ont le même prix.
- Parité : $S_0 + P = C + \mathrm{VA}(K)$. Options européennes, mêmes $K$ et $T$, pas de dividende.
- Un prix manque : calcule le montage connu, puis isole.
- Un prix ment : vends le montage cher, achète son jumeau, vérifie que la fin fait zéro.
- Bornes du call : $\max(S_0 - \mathrm{VA}(K) ; 0)$ et $S_0$. Bornes du put : $\max(\mathrm{VA}(K) - S_0 ; 0)$ et $\mathrm{VA}(K)$.
- Avant d'agir : options jumelles, dividende, heure des prix, frais, ordres ensemble.
:::

:::references
- [hull-options] couvre : la parité call-put, les bornes du prix d'une option et l'effet des dividendes, en anglais.
- [mit-15-401] couvre : les options et le raisonnement par absence d'arbitrage, en anglais.
:::
