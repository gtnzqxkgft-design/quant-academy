## Vendredi, il faut signer {#S1}

:::presentation
Crestane fabrique des skis. Vendredi, elle peut emprunter $7$ millions pour une ligne neuve. En année normale, tout va bien. Il y a trois ans, la neige n'est pas venue et un quart des ventes a disparu. Combien peut-elle emprunter sans se mettre à la merci d'un hiver ? Ce chapitre donne les quatre mesures que regarde un banquier, puis les refait dans la mauvaise année.
:::

:::objectifs
- Calculer une dette nette, un gearing, une dette nette sur EBITDA et une couverture des intérêts.
- Refaire ces ratios après une baisse d'activité et dire lequel bouge le plus.
- Trouver le point bas de la trésorerie et distinguer un manque d'argent d'un excès de dettes.
- Transformer ces calculs en un montant d'emprunt défendable.
:::

Crestane est un exemple fictif ; ses montants sont en millions d'euros, notés M€. L'**EBITDA** est ce que l'activité dégage en un an avant l'usure des machines, les intérêts et l'impôt. Le **REX**, résultat d'exploitation, vient après cette usure.

:::definition id=def-dette-nette titre="Dette nette et gearing"
**Dette nette** : dettes envers les financeurs (emprunts, obligations, découverts), moins la trésorerie et les placements disponibles tout de suite. Les dettes envers les fournisseurs n'y sont pas : elles sont dans le BFR.

**Gearing**, ou ratio d'endettement : dette nette divisée par les capitaux propres, en %.

Deux conventions à vérifier : les dettes de location sont comptées ou non ; certains divisent par la dette **plus** les capitaux propres.
:::

Emprunter ne change pas la dette nette : la dette et la caisse montent ensemble. C'est la dépense qui la fait monter.

:::definition id=def-dette-ebitda titre="Dette nette sur EBITDA"
Dette nette divisée par l'EBITDA d'une année. Le résultat se lit en « fois », ou en années d'EBITDA. Dans le métier, on dit souvent « le levier » : ce n'est ni le levier opérationnel, ni l'effet de levier sur le ROE.
:::

:::exemple titre="Crestane avant et après la signature"
Exemple fictif, en M€ : emprunts $17$, caisse $4$, capitaux propres $20$, EBITDA $9$. La ligne neuve coûte $7$, empruntés puis dépensés. Elle ne tournera que l'an prochain.

--- solution ---

1. Dette nette : $17 - 4 = 13$ avant, $13 + 7 = 20$ après.
2. Gearing : $13 / 20 = 65$ % avant, $20 / 20 = 100$ % après.
3. Dette nette sur EBITDA : $13 / 9 \approx 1{,}4$ fois avant, $20 / 9 \approx 2{,}2$ fois après. Le contrat plafonne à $4$.
:::

:::attention
« $2{,}2$ fois » ne veut pas dire « remboursé en $2{,}2$ ans ». L'EBITDA paie d'abord les intérêts, l'impôt, les machines à remplacer et la hausse du BFR. Pour Crestane, il reste $3{,}2$ M€ par an : un peu plus de six ans.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
Exemple fictif, en M€ : emprunts $26$, découvert $4$, trésorerie $9$, capitaux propres $28$. Quel est le gearing, en % ?
:::

:::point id=P2 type=nombre reponse="2.2" unite="fois"
Exemple fictif, en M€ : dette nette $33$, résultat d'exploitation $11$, amortissements $4$. Combien vaut dette nette sur EBITDA ?
:::

## Un hiver sans neige {#S2}

Quand les ventes baissent, les coûts variables baissent avec elles : on achète moins de bois, on expédie moins de skis. Les coûts fixes restent. C'est pourquoi un quart de ventes en moins enlève bien plus d'un quart de l'EBITDA.

:::exemple titre="L'hiver sans neige, ligne par ligne"
Exemple fictif, en M€. Hiver normal : ventes $40$, coûts variables $20$, coûts fixes $11$, usure $3$, intérêts $1{,}2$. Les ventes perdent $25$ % à prix constants. Dette nette $20$.

--- solution ---

1. Marge sur coûts variables : $30 - 15 = 15$, au lieu de $20$.
2. EBITDA : $15 - 11 = 4$, au lieu de $9$.
3. Dette nette sur EBITDA : $20 / 4 = 5$ fois. Le plafond de $4$ est franchi, sans un euro de dette en plus.
4. La dette nette ne baisse pas : $4 - 1{,}2 - 2{,}8 = 0$ une fois payés les intérêts et les machines à remplacer.
:::

:::definition id=def-couverture titre="Couverture des intérêts"
REX divisé par les intérêts de l'année. À $1$, tout le résultat d'exploitation part à la banque. Sous $1$, il ne suffit plus. Certains contrats partent de l'EBITDA : le nombre est alors plus grand. Écris la recette à côté du ratio.
:::

:::propriete id=prop-choc titre="Le même choc, ratio par ratio"
On suppose les coûts fixes, l'usure, les intérêts et la dette nette inchangés. Si la marge perdue $p$ reste inférieure au REX de départ :

- dette nette sur EBITDA est multipliée par $\dfrac{\text{EBITDA}}{\text{EBITDA} - p}$ ;
- la couverture est divisée par $\dfrac{\text{REX}}{\text{REX} - p}$.

Dès qu'il y a de l'usure, le REX est plus petit que l'EBITDA : c'est la couverture qui bouge le plus.
:::

:::demonstration de=prop-choc
**Idée.** La même perte $p$ frappe deux résultats de tailles différentes.

1. Les coûts fixes ne bougent pas : l'EBITDA perd exactement la marge perdue, $p$.
2. L'usure ne bouge pas : le REX perd lui aussi $p$.
3. Dette nette divisée par $\text{EBITDA} - p$, comparée à dette nette divisée par $\text{EBITDA}$ : le rapport des deux est $\text{EBITDA} / (\text{EBITDA} - p)$.
4. Même calcul pour la couverture : elle passe de $\text{REX} / I$ à $(\text{REX} - p) / I$, donc elle est divisée par $\text{REX} / (\text{REX} - p)$.
5. Un résultat $r$ donne $r / (r - p) = 1 / (1 - p / r)$ : plus $r$ est petit, plus ce nombre est grand. Le REX est le plus petit des deux.
:::

:::python
```python
marge, fixes, usure, interets, dette = 20, 11, 3, 1.2, 20
for baisse in (0, 15, 25):
    ebitda = marge * (1 - baisse / 100) - fixes
    rex = ebitda - usure
    print(baisse, round(ebitda, 2), round(dette / ebitda, 2), round(rex / interets, 2))
```

```sortie
0 9.0 2.22 5.0
15 6.0 3.33 2.5
25 4.0 5.0 0.83
```
:::

:::point id=P3 type=nombre reponse="3.5" unite="fois"
Exemple fictif, en M€ : ventes $60$, coûts variables $60$ % des ventes, coûts fixes $10$, dette nette $28$. Les ventes perdent $25$ %. Combien vaut alors dette nette sur EBITDA ?
:::

:::point id=P4 type=nombre reponse="2.5" unite="fois"
Exemple fictif, en M€ : REX $7$, dette brute $70$ au taux de $4$ % par an. Combien vaut la couverture des intérêts ?
:::

## Novembre {#S3}

:::definition id=def-liquidite titre="Liquidité générale et liquidité réduite"
**Liquidité générale** : actif courant (stocks, factures à encaisser, caisse), divisé par passif courant (ce qu'il faut payer dans l'année, échéances d'emprunt comprises).

**Liquidité réduite** : le même rapport, sans les stocks. L'écart entre les deux mesure ce qui dépend d'une vente à venir.
:::

:::exemple titre="Vingt contre huit"
Exemple fictif, en M€. Crestane au 30 septembre : skis $14$, factures $2$, caisse $4$ ; à payer dans l'année $8$, dont $3$ de fournisseurs.

--- solution ---

1. Générale : $20 / 8 = 2{,}5$. Réduite : $6 / 8 = 0{,}75$.
2. Elle paie aussitôt ses fournisseurs. Générale : $17 / 5 = 3{,}4$. Réduite : $3 / 5 = 0{,}6$.
3. Le même paiement améliore un ratio et dégrade l'autre : aucun des deux ne suffit.
:::

:::definition id=def-point-bas titre="Le point bas de trésorerie"
Le plus petit solde du compte sur la période, calculé fin de mois après fin de mois. S'il est négatif, il faut un financement d'au moins ce montant, ou déplacer une date. À l'intérieur d'un mois, le creux peut être plus profond encore.
:::

Un tableau à quatre lignes suffit. Crestane part de $4$ M€ : fin octobre $2$, fin novembre $-2$, fin décembre $-1$, fin janvier $4$. L'échéance d'emprunt de $3$ M€ tombe en novembre, avant les ventes. Déplacée en janvier, elle laisse $2$, $1$, $2$, puis $4$.

:::definition id=def-defaut titre="Liquide, solvable, en défaut"
- **Solvable** : les biens dépassent les dettes.
- **Liquide** : l'argent est disponible le jour où il faut payer.
- **Défaut de paiement** : une échéance n'est pas payée à sa date.

Dépasser un plafond du contrat (une clause financière, *covenant* en anglais) n'est pas un impayé. Mais, selon le contrat, la banque peut alors demander le remboursement anticipé ou renégocier.
:::

:::point id=P5 type=nombre reponse="0.75"
Exemple fictif, en k€ : stocks $24$, factures à encaisser $9$, caisse $3$, à payer dans l'année $16$. Combien vaut la liquidité réduite ?
:::

:::point id=P6 type=nombre reponse="-9" unite="k€"
Exemple fictif, en k€. Caisse au 1er mars : $12$. Mars : entrées $8$, sorties $15$. Avril : entrées $6$, sorties $20$. Mai : entrées $30$, sorties $14$. Quel est le solde de fin de mois le plus bas ?
:::

## Combien emprunter ? {#S4}

:::methode titre="Partir de la mauvaise année"
1. Choisir un choc que l'on a déjà vu, pas un choc inventé pour rassurer.
2. Refaire le compte de résultat : marge, EBITDA, REX. Les coûts fixes se retirent en entier.
3. Dette nette permise : le plafond du contrat, fois cet EBITDA.
4. Retirer la dette nette déjà là. Le reste est l'emprunt maximal.
5. Vérifier le calendrier, puis garder une marge : un stock invendu fait aussi monter la dette nette.
:::

:::exemple titre="Régler l'emprunt sur l'hiver sans neige"
Exemple fictif, en M€ : EBITDA sans neige $4$, dette nette avant le projet $13$. Le conseil s'impose $3{,}75$ fois au plus.

--- solution ---

1. Dette nette permise : $3{,}75 \times 4 = 15$.
2. Emprunt : $15 - 13 = 2$ M€. Le reste de la ligne demande un autre financement, celui des actionnaires par exemple, ou une ligne plus petite.
:::

:::attention
$+125$ % et $-83$ % ne se comparent pas : une baisse s'arrête à $-100$ %, une hausse n'a pas de limite. Compare des multiplications : dette nette sur EBITDA est multipliée par $2{,}25$, la couverture divisée par $6$.
:::

## Comme en entretien {#S5}

On ne te demandera pas seulement « combien ? », mais « et si cela tourne mal ? ». Donne le ratio, l'hypothèse derrière, puis la décision.

:::exemple titre="Combien prêter à Crestane ?"
Exemple fictif, en M€. Plafond : $4$ fois. Dette nette $13$, EBITDA $4$ sans neige. Le projet coûte $7$.

--- solution ---

1. **Comment y penser.** Dette permise la mauvaise année : $4 \times 4 = 16$. Déjà prise : $13$.
2. Reste : $16 - 13 = 3$ M€, sans aucune marge pour un stock invendu.
3. **À voix haute.** « Sept millions tiennent si la neige vient, pas si elle manque. Je n'irais pas au-delà de trois, et je déplacerais l'échéance de novembre en janvier. »
:::

:::resume
- Dette nette : dettes envers les financeurs, moins la caisse. Emprunter ne la change pas, dépenser si.
- Gearing : dette nette sur capitaux propres. Dette nette sur EBITDA : le poids de la dette face à l'activité. Couverture : REX sur intérêts.
- Dans la mauvaise année, on refait le compte de résultat ; les coûts fixes se retirent en entier. La couverture bouge le plus.
- Liquidité réduite : sans les stocks. Mais c'est le calendrier qui montre le point bas.
- Clause franchie, trou de caisse, biens insuffisants : trois problèmes, trois remèdes.
- Un emprunt se règle sur la mauvaise année.
:::

:::references
- [vernimmen] couvre : la dette nette, l'endettement, la couverture des intérêts et la liquidité, présentation française.
- [openstax-finance] couvre : les ratios d'endettement, de couverture et de liquidité, en anglais.
:::
