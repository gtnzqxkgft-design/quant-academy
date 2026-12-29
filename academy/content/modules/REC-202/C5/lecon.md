## Avant d'écrire {#S1}

:::presentation
Certaines banques d'affaires et certains fonds font passer une épreuve écrite : des comptes, quelques données de marché, une société à valoriser, une page de conclusion. Rien n'y est nouveau pour toi. La difficulté est de tout enchaîner contre la montre, et de rendre une copie complète.
:::

:::objectifs
- Traiter comptes, valorisation et synthèse en 90 minutes.
- Répartir son temps selon les points.
- Avancer malgré un blocage, avec une hypothèse écrite.
- Contrôler signes, unités et ordres de grandeur.
- Rendre une copie complète, avec une conclusion.
:::

Toutes les sociétés de ce chapitre sont fictives. Le format des épreuves change d'un recruteur à l'autre : demande la durée et le matériel autorisé avant le jour venu.

## Des minutes contre des points {#S2}

:::definition id=def-cadence titre="Cadence"
La cadence est le nombre de minutes disponibles par point : le temps de travail, sans la lecture ni la relecture, divisé par le total des points.
:::

:::methode titre="Les cinq premières minutes"
1. Lire tout le sujet, y compris la dernière question.
2. Calculer la cadence.
3. Écrire en marge l'heure de fin de chaque question.
4. Repérer les résultats dont la suite dépend.
:::

:::attention
Bloqué ? Écris la méthode, pose une valeur plausible en l'annonçant, puis continue avec elle. Une suite juste, bâtie sur un nombre annoncé, peut encore rapporter des points. Une page blanche n'en rapporte aucun.
:::

:::point id=P1 type=nombre reponse="15" unite="min"
$60$ minutes de travail pour $20$ points. Combien de minutes pour une question de $5$ points ?
:::

## Nettoyer les comptes {#S3}

:::definition id=def-normalise titre="EBITDA normalisé"
C'est l'EBITDA publié, sans ce qui ne reviendra pas : on retire les gains exceptionnels et on rajoute les charges exceptionnelles. Une charge « exceptionnelle » qui revient chaque année ne se rajoute pas.
:::

:::definition id=def-dette titre="Dette nette"
Dettes financières, moins trésorerie, plus les engagements qui y ressemblent, comme des retraites promises et non couvertes.
:::

:::point id=P2 type=nombre reponse="38" unite="M€"
EBITDA publié : $40$ M€, dont un gain exceptionnel de $5$ M€ et une charge exceptionnelle de $3$ M€. Quel est l'EBITDA normalisé ?
:::

## Descendre jusqu'au flux {#S4}

:::methode titre="Le flux disponible, en quatre lignes"
1. EBITDA moins amortissements : résultat d'exploitation.
2. Moins l'impôt.
3. Plus les amortissements, qui ne sortent pas de la caisse.
4. Moins les investissements, moins la hausse du BFR.
:::

:::attention
C'est la **variation** du BFR qui compte, pas son niveau. S'il baisse, le flux augmente.
:::

:::point id=P3 type=nombre reponse="18" unite="M€"
Résultat d'exploitation après impôt : $24$ M€. Amortissements : $10$ M€. Investissements : $14$ M€. Hausse du BFR : $2$ M€. Quel est le flux disponible ?
:::

## Deux valeurs {#S5}

:::propriete id=prop-valeur titre="La forme courte"
Un flux $F$ attendu dans un an, qui grandit ensuite au rythme $g$ pour toujours, vaut $\frac{F}{t - g}$ au taux $t$, si $t > g$.
:::

:::demonstration de=prop-valeur
La valeur est la somme des flux actualisés : $\frac{F}{1 + t} + \frac{F(1 + g)}{(1 + t)^2} + \dots$ C'est une série géométrique de premier terme $\frac{F}{1 + t}$ et de raison $\frac{1 + g}{1 + t}$, plus petite que $1$ car $g < t$. Sa somme est $\frac{F}{1 + t} \times \frac{1}{1 - \frac{1 + g}{1 + t}} = \frac{F}{t - g}$.
:::

:::methode titre="De l'entreprise à l'action"
1. Valeur de l'entreprise, par les flux.
2. Moins la dette nette : valeur des actions.
3. Divisée par le nombre d'actions.
4. Refaire avec les multiples du secteur, puis commenter l'écart.
:::

:::point id=P4 type=nombre reponse="200" unite="M€"
Flux de l'an prochain : $16$ M€. Taux : $10$ %. Croissance : $2$ %. Quelle est la valeur de l'entreprise ?
:::

## Dix secondes de contrôle {#S6}

:::methode titre="Trois contrôles"
1. **Le signe** : endettée, une société vaut plus que ses actions.
2. **L'unité** : des millions d'euros divisés par des millions d'actions donnent des euros.
3. **L'ordre de grandeur** : la marge et le multiple obtenus ressemblent-ils à ceux du secteur ?
:::

Donne aussi la valeur pour un taux plus haut d'un point. Avec $2$ % de croissance, passer de $9$ % à $10$ % fait perdre un huitième de la valeur.

:::point id=P5 type=nombre reponse="6"
Valeur trouvée par les flux : $270$ M€. EBITDA : $45$ M€. Quel multiple d'EBITDA as-tu obtenu ?
:::

## Cinq phrases {#S7}

:::definition id=def-synthese titre="Synthèse"
Cinq phrases, dans cet ordre : la réponse, la base du calcul, les deux méthodes, la raison de l'écart, la décision avec ce que tu vérifierais.
:::

:::attention
Le temps de la synthèse est réservé dès le début. Si les calculs débordent, arrête-les.
:::

:::point id=P6 type=nombre reponse="6" unite="min"
Tu écris $15$ mots par minute. Ta synthèse fait $90$ mots. Combien de minutes réserves-tu ?
:::

## Comme en entretien {#S8}

:::exemple titre="Sujet complet : Halvorn, 90 minutes, 25 points"
Halvorn fabrique des composants de radar. Montants en M€.

- Chiffre d'affaires : $400$. EBITDA publié : $56$, dont un gain exceptionnel de $4$ et une charge exceptionnelle de $8$.
- Amortissements : $20$. Investissements : $24$. Hausse du BFR : $6$. Impôt : $25$ %.
- Dettes : $100$. Trésorerie : $30$. Retraites non couvertes : $10$. Actions : $20$ millions.
- Croissance du flux : $5$ % l'an prochain, puis $2$ % par an. Taux : $9$ %. Le secteur se paie $6$ fois l'EBITDA et grandit plus vite.

Questions : EBITDA normalisé et marge ($4$ points) ; dette nette ($3$) ; flux disponible ($5$) ; valeur par les flux et par action ($4$) ; valeur par les multiples ($2$) ; contrôles ($2$) ; synthèse ($5$).

--- solution ---

1. Cadence : $5$ minutes de lecture, $10$ de relecture, donc $\frac{75}{25} = 3$ minutes par point.
2. EBITDA normalisé : $56 - 4 + 8 = 60$. Marge : $\frac{60}{400}$, soit $15$ %.
3. Dette nette : $100 - 30 + 10 = 80$.
4. Flux disponible : $(60 - 20) \times 0{,}75 + 20 - 24 - 6 = 20$. L'an prochain : $20 \times 1{,}05 = 21$.
5. Par les flux : $\frac{21}{0{,}07} = 300$, puis $\frac{300 - 80}{20} = 11$ € par action.
6. Par les multiples : $6 \times 60 = 360$, puis $\frac{360 - 80}{20} = 14$ € par action.
7. Contrôles : multiple obtenu, $\frac{300}{60} = 5$ fois, sous les $6$ du secteur. À $10$ % : $\frac{21}{0{,}08} = 262{,}5$, donc environ $9{,}10$ € par action.
8. Synthèse : « Halvorn vaut entre $11$ et $14$ € par action. Le calcul part d'un EBITDA de $60$ M€, sans les éléments exceptionnels. Le bas vient des flux, le haut des sociétés comparables. L'écart s'explique par une croissance plus faible que celle du secteur. Je retiens $12$ €, et je vérifierais d'abord le carnet de commandes. »
:::

**Ton tour.** Fais le dernier exercice de ce chapitre chronomètre en main, puis écris ta synthèse à la main. Note-toi : un point par ligne de calcul juste, un point par phrase utile de la synthèse.

## Récapitulatif {#S9}

:::resume
- Lire tout, calculer la cadence, noter les heures.
- Nettoyer : retirer les gains, rajouter les charges uniques.
- Flux : impôt, amortissements, investissements, BFR.
- Valeur : flux **suivant** sur taux moins croissance.
- Contrôler : signe, unité, ordre de grandeur.
- Synthèse : la réponse d'abord.
:::

:::references
- [vernimmen-quiz] couvre : des questions de finance d'entreprise pour s'entraîner ; en français.
- [mi-ib-questions] couvre : les questions techniques les plus fréquentes ; en anglais.
:::
