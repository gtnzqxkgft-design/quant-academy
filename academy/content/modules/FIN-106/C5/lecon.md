## Une phrase trop belle {#S1}

:::presentation
« Empruntons, rachetons la moitié de nos actions, et le bénéfice par action gagne $50\ \%$. » La phrase est exacte. La conclusion que tout le monde en tire ne l'est pas. Pour le voir, on rejoue la même opération dans trois mondes : sans impôt ni accident, puis avec l'impôt, puis avec l'impôt et la peur de la faillite. Dans le premier, la dette ne crée rien. Dans le deuxième, elle prend à l'État. Dans le troisième, il faut s'arrêter à temps.
:::

:::objectifs
- Calculer le ROE et le bénéfice par action après un rachat payé par la dette, et dire quand le levier joue contre les actionnaires.
- Prouver que, sans impôt ni accident, la dette ne change pas la valeur d'une entreprise.
- Calculer le rendement exigé par les actionnaires quand la dette monte, sans et avec impôt.
- Chiffrer l'économie d'impôt d'une dette, sans fin ou remboursée.
- Peser cette économie contre les coûts de détresse, et choisir un niveau de dette.
:::

Valbrune (exemple fictif) exploite des parkings souterrains. Elle gagne en moyenne $10$ M€ par an, sans dette. Ses $5$ millions d'actions valent $20$ € chacune, soit $100$ M€. Son président propose d'emprunter $50$ M€ à $5\ \%$ et de racheter la moitié des actions. Le rendement $k_0 = 10\ \%$ est donné : l'estimer sera l'objet d'un prochain module.

Dans toute cette section, il n'y a pas d'impôt.

:::definition id=def-levier-roe titre="Le ROE après un rachat payé par la dette"
Le résultat d'exploitation (REX) ne bouge pas. Le bénéfice perd les intérêts ; les capitaux propres perdent la somme rachetée.

$\text{ROE} = \dfrac{\text{REX} - \text{intérêts}}{\text{capitaux propres} - \text{dette}}$

On suppose ici que tout l'argent emprunté sert à racheter des actions.
:::

:::exemple titre="Valbrune, avant et après"
Exemple fictif, sans impôt. Au bilan, $100$ M€ de capitaux propres. Que deviennent le ROE et le bénéfice par action ?

--- solution ---

1. Avant : ROE $10 / 100 = 10\ \%$ ; bénéfice par action $10 / 5 = 2$ €.
2. Intérêts : $50 \times 5\ \% = 2{,}5$ M€. Bénéfice : $7{,}5$ M€.
3. Après : ROE $7{,}5 / 50 = 15\ \%$ ; bénéfice par action $7{,}5 / 2{,}5 = 3$ €.
:::

Le levier marche dans les deux sens. Les deux ROE sont égaux quand l'activité rapporte exactement le taux de la dette : ici $5\ \%$ de $100$, soit $5$ M€. En dessous, la dette fait baisser le ROE.

:::propriete id=prop-risque titre="Ce que la dette fait aux secousses"
Sans impôt, une dette $D$ à taux fixe remplace des actions, et il reste $E$ en actions. L'activité ne change pas. Alors l'écart-type du ROE est multiplié par $1 + \dfrac{D}{E}$.

Dans ce chapitre, $D$ est la dette (ni un dividende, ni la duration), et $E$ la valeur des actions.
:::

:::demonstration de=prop-risque
**Idée.** Les intérêts sont les mêmes chaque année : ils déplacent les résultats, sans les rapprocher ni les écarter.

1. Avant, la mise est $E + D$. Un écart de $1$ M€ sur le REX déplace le ROE de $\dfrac{1}{E + D}$.
2. Après, les intérêts sont fixes : l'écart de $1$ M€ reste entier, mais la mise n'est plus que $E$. Il déplace le ROE de $\dfrac{1}{E}$.
3. Le rapport des deux est $\dfrac{E + D}{E} = 1 + \dfrac{D}{E}$. Tous les écarts sont multipliés par ce nombre, donc l'écart-type aussi.
:::

:::finance faits="sp500_baisse_2007_2009_pct"
Du 9 octobre 2007 au 9 mars 2009, l'indice S&P 500 a perdu 56,78 %. Un particulier qui aurait doublé sa mise en empruntant aurait perdu deux fois ce pourcentage de son propre argent : plus que tout ce qu'il avait. Le levier ne change pas l'indice. Il change celui qui encaisse la chute.
:::

:::point id=P1 type=nombre reponse="15" unite="%"
Exemple fictif, sans impôt. Une société a $120$ M€ de capitaux propres et aucune dette. Elle emprunte $40$ M€ à $6\ \%$ et rachète des actions pour cette somme. Son résultat d'exploitation est de $14{,}4$ M€. Quel est son ROE après l'opération, en % ?
:::

## Monde 1 : les voitures ne savent pas {#S2}

Pas d'impôt, pas d'accident. Une entreprise sans dette vaut $V_U$. Sa jumelle endettée a une dette $D$ et des actions qui valent $E$ en bourse : $V_L = E + D$.

:::propriete id=prop-mm1 titre="Première proposition de Modigliani et Miller"
Si toutes ces conditions sont réunies :

- pas d'impôt, ni de frais pour acheter, vendre ou émettre des titres ;
- pas de coûts causés par une faillite ou par la peur d'une faillite ;
- tout le monde emprunte et prête au même taux ;
- tout le monde a les mêmes informations, et la dette ne change pas les recettes ;

alors $V_L = V_U$. La façon de financer l'entreprise ne change pas sa valeur.
:::

:::demonstration de=prop-mm1
**Idée.** On fabrique soi-même une copie des actions de L, avec des actions de U et un emprunt personnel. On suppose ici que L paie ses intérêts chaque année.

1. J'achète une part $x$ de U, et j'emprunte $xD$ au taux $k_d$. Cela me coûte $x V_U - xD = x(V_U - D)$.
2. Chaque année, je touche $x \times \text{REX}$ et je paie $x k_d D$. Il me reste $x(\text{REX} - k_d D)$.
3. C'est exactement ce que rapporte une part $x$ des actions de L, bonne ou mauvaise année.
4. Deux placements qui rapportent la même chose dans tous les cas ont le même prix : $x(V_U - D) = xE$.
5. Donc $V_U = E + D = V_L$.

Si L était la moins chère, on ferait l'échange inverse : acheter une part de ses actions **et** la même part de sa dette, c'est racheter toute la recette.
:::

Ce raisonnement s'appelle un **arbitrage**. Il servira encore pour les contrats à terme et les options.

:::exemple titre="Deux parkings jumeaux"
Exemple fictif, sans impôt. U et L gagnent $10$ M€ par an. U vaut $100$ M€. L doit $50$ M€ à $5\ \%$, et ses actions valent $55$ M€. Tu possèdes $10\ \%$ des actions de L. Que fais-tu ?

--- solution ---

1. L vaut $55 + 50 = 105$ M€, plus que sa jumelle. Tu vends tes actions : $5{,}5$ M€.
2. Tu empruntes $10\ \%$ de la dette de L : $5$ M€. Tu as $10{,}5$ M€.
3. Tu achètes $10\ \%$ de U pour $10$ M€. Il te reste $0{,}5$ M€.
4. Ton revenu : $1 - 0{,}25 = 0{,}75$ M€ par an, comme avant. Le gain ne coûte rien et n'ajoute aucun risque.
:::

:::attention
Lis ce théorème à l'envers. Il ne dit pas que la dette est sans effet dans la vraie vie. Il dit où chercher : si la dette change la valeur, c'est par l'impôt, les accidents, l'accès au crédit ou l'information. Le bénéfice par action n'est pas dans la liste.
:::

:::point id=P2 type=nombre reponse="75" unite="M€"
Exemple fictif, sans impôt ni risque de faillite. Une société sans dette gagne $9$ M€ par an, sans fin, et ses actionnaires exigent $7{,}5\ \%$. Elle emprunte $45$ M€ et rachète des actions. Combien valent ensuite ses actions, en M€ ?
:::

## Monde 1 : être payé pour avoir peur {#S3}

Toujours ni impôt ni accident. Le gâteau n'a pas changé, mais les actionnaires passent en dernier. Le rendement qu'ils exigent s'appelle le **coût des fonds propres**, $k_e$. Sans dette, il vaut $k_0$. Le taux de la dette est $k_d$.

:::propriete id=prop-mm2 titre="Seconde proposition de Modigliani et Miller"
Sous les conditions de la première proposition, avec un taux de dette $k_d$ constant :

$k_e = k_0 + (k_0 - k_d) \times \dfrac{D}{E}$

$D$ et $E$ sont des valeurs de marché. Si $k_0 > k_d$, le rendement exigé monte avec la dette.
:::

:::demonstration de=prop-mm2
**Idée.** Les prêteurs et les actionnaires se partagent ce que l'activité rapporte, et rien d'autre.

1. L'activité rapporte $k_0 (E + D)$ par an, car la valeur totale est la même qu'avant.
2. Les prêteurs reçoivent $k_d D$, les actionnaires $k_e E$. Donc $k_e E + k_d D = k_0 E + k_0 D$.
3. On retire $k_d D$ des deux côtés : $k_e E = k_0 E + (k_0 - k_d) D$.
4. On divise par $E$ : $k_e = k_0 + (k_0 - k_d) \dfrac{D}{E}$.
:::

:::exemple titre="Pourquoi le cours de Valbrune ne bouge pas"
Exemple fictif, sans impôt. Après l'opération, le bénéfice par action est de $3$ €. Combien vaut l'action ?

--- solution ---

1. $D = 50$ et $E = 50$, donc $\dfrac{D}{E} = 1$.
2. $k_e = 10 + (10 - 5) \times 1 = 15\ \%$.
3. Cours : $\dfrac{3}{0{,}15} = 20$ €. Le bénéfice par action gagne $50\ \%$, le rendement exigé aussi.
:::

:::attention
« La dette coûte $5\ \%$, les actions $10\ \%$ : remplaçons les secondes par la première. » Le coût de la dette est le taux de la banque **plus** ce qu'elle fait exiger en plus aux actionnaires. Avec $80$ M€ de dette et $20$ d'actions, $k_e = 30\ \%$, et le coût moyen reste $0{,}8 \times 5 + 0{,}2 \times 30 = 10\ \%$.
:::

Quand la dette devient énorme, les prêteurs prennent peur à leur tour et $k_d$ monte. La formule ne s'applique plus avec un taux constant, mais la première proposition, elle, ne change pas tant qu'il n'y a pas de coûts de faillite.

:::point id=P3 type=nombre reponse="10.5" unite="%"
Exemple fictif, sans impôt. Sans dette, une société verrait ses actionnaires exiger $8\ \%$. Elle doit $60$ M€ à $3\ \%$, et ses actions valent $120$ M€ en bourse. Quel est le coût de ses fonds propres, en % ?
:::

## Monde 2 : l'État s'assoit à la table {#S4}

On ajoute un impôt au taux $\tau$, sans accident. Les intérêts se retirent du bénéfice avant l'impôt ; les dividendes, non. En France, le taux normal est de $25\ \%$, et la déduction des intérêts est plafonnée au-delà d'un seuil.

:::exemple titre="Qui reçoit quoi, chaque année"
Exemple fictif, en M€ par an, impôt de $25\ \%$. U et L ont un REX de $10$. L paie $2{,}5$ d'intérêts. Compare ce que reçoivent ceux qui les financent.

--- solution ---

1. U : impôt $2{,}5$ ; actionnaires $7{,}5$.
2. L : impôt $(10 - 2{,}5) \times 0{,}25 = 1{,}875$ ; prêteurs $2{,}5$ ; actionnaires $5{,}625$.
3. Prêteurs et actionnaires de L reçoivent $8{,}125$, soit $0{,}625$ de plus. C'est $25\ \%$ des intérêts.
:::

:::propriete id=prop-impot titre="La valeur de l'économie d'impôt"
Si la dette $D$ est gardée sans fin, si le taux d'impôt $\tau$ est constant et si les bénéfices dépassent toujours les intérêts, l'**économie d'impôt** (*tax shield*) vaut $\tau D$, et :

$V_L = V_U + \tau D$
:::

:::demonstration de=prop-impot
**Idée.** On actualise chaque année d'impôt évité au taux de la dette, car elle est aussi sûre que les intérêts.

1. Chaque année, les intérêts sont $k_d D$. Ils évitent $\tau k_d D$ d'impôt.
2. Cette somme revient sans fin : c'est une rente perpétuelle, qui vaut $\dfrac{\tau k_d D}{k_d}$.
3. Le taux se simplifie : il reste $\tau D$.
4. Prêteurs et actionnaires de L reçoivent chaque année ce que reçoivent ceux de U, plus cette économie. Donc $V_L = V_U + \tau D$.
:::

:::attention
$\tau D$ suppose une dette éternelle. Pour une dette de $50$ M€ à $5\ \%$ remboursée en une fois dans cinq ans, l'économie est de $0{,}625$ M€ par an pendant cinq ans : $0{,}625 \times 4{,}329 = 2{,}7$ M€, et non $12{,}5$.
:::

:::propriete id=prop-mm2-impot titre="Le coût des fonds propres, avec impôt"
Sous les mêmes hypothèses :

$k_e = k_0 + (k_0 - k_d)(1 - \tau) \times \dfrac{D}{E}$
:::

:::demonstration de=prop-mm2-impot
**Idée.** Même partage qu'avant, mais l'État paie une part $\tau$ des intérêts.

1. Le revenu de U est $k_0 V_U$. Celui des actionnaires de L est ce revenu, moins les intérêts nets d'impôt : $k_e E = k_0 V_U - (1 - \tau) k_d D$.
2. Or $V_U = V_L - \tau D = E + D - \tau D = E + (1 - \tau) D$.
3. On remplace : $k_e E = k_0 E + k_0 (1 - \tau) D - k_d (1 - \tau) D$.
4. On divise par $E$ : c'est la formule annoncée.
:::

:::exemple titre="Valbrune, avec l'impôt"
Exemple fictif, impôt de $25\ \%$. Que vaut l'action quand l'opération est annoncée ?

--- solution ---

1. Sans dette : $V_U = \dfrac{10 \times 0{,}75}{0{,}10} = 75$ M€, soit $15$ € par action.
2. Avec dette : $V_L = 75 + 12{,}5 = 87{,}5$ M€.
3. Le marché comprend tout de suite. Dès l'annonce, l'action vaut $\dfrac{87{,}5}{5} = 17{,}50$ €. Le rachat se fait à ce prix : $\dfrac{50}{17{,}5} = 2{,}857$ millions d'actions.
4. Il reste $E = 37{,}5$ M€. Vérification : $k_e = 10 + 5 \times 0{,}75 \times \dfrac{50}{37{,}5} = 15\ \%$, et $\dfrac{5{,}625}{0{,}15} = 37{,}5$.
:::

:::point id=P4 type=nombre reponse="155" unite="M€"
Exemple fictif, impôt de $25\ \%$, sans coûts de détresse. Une société vaut $140$ M€ sans dette. Elle prend une dette perpétuelle de $60$ M€ à $4\ \%$ pour racheter des actions. Combien vaut l'entreprise entière, actions et dette ensemble, en M€ ?
:::

## Monde 3 : jusqu'où s'endetter ? {#S5}

L'impôt reste, et les accidents arrivent. Avec $\tau D$ seul, il faudrait s'endetter sans limite. Presque personne ne le fait.

:::definition id=def-detresse titre="La détresse financière et ses coûts"
Une société est en **détresse financière** (*financial distress*) quand elle peine à payer ce qu'elle doit, ou quand on craint qu'elle n'y arrive pas.

- Coûts **directs** : tribunal, avocats, experts.
- Coûts **indirects** : clients et salariés qui partent, fournisseurs qui exigent d'être payés d'avance, projets rentables abandonnés faute d'argent.
:::

Les intérêts prévus au contrat ne sont pas un coût de détresse : c'est le prix normal du prêt. Et une société peut payer ces coûts sans jamais faire faillite.

Leur valeur d'aujourd'hui se calcule comme celle d'un sinistre pour un assureur : la probabilité de l'accident, multipliée par ce qu'il coûterait, en valeur actuelle. Une dette de $60$ M€ qui évite $15$ M€ d'impôt, mais crée $10\ \%$ de risque de perdre $90$ M€, ajoute donc en moyenne $15 - 9 = 6$ M€.

:::definition id=def-compromis titre="La théorie du compromis"
La **théorie du compromis** (*trade-off theory*) met deux forces en balance :

$V_L = V_U + \tau D - \text{valeur actuelle des coûts de détresse}$

On augmente la dette tant que l'économie d'impôt ajoutée dépasse les coûts ajoutés. Le meilleur niveau est là où les deux s'égalisent.
:::

:::exemple titre="La réponse à Octave"
Exemple fictif. Pour Valbrune, on suppose que la valeur actuelle des coûts de détresse est $0{,}0025 \times D^2$, en M€. Quelle dette choisir ?

--- solution ---

1. $V(D) = 75 + 0{,}25 D - 0{,}0025 D^2$ : une parabole tournée vers le bas.
2. Sommet : $D = \dfrac{0{,}25}{2 \times 0{,}0025} = 50$ M€.
3. $V = 75 + 12{,}5 - 6{,}25 = 81{,}25$ M€, soit $16{,}25$ € par action : $+8{,}3\ \%$, et non $+50\ \%$.
:::

Octave voudrait $80$ M€ de dette. Quelques lignes suffisent pour lui répondre.

:::python
```python
def valeur(dette, impot=0.25, base=75):
    economie = impot * dette
    detresse = 0.0025 * dette ** 2
    return base + economie - detresse

for dette in (0, 20, 50, 80, 100):
    v = valeur(dette)
    print("dette", dette, ": valeur", v, "- action", v / 5)

meilleure = max(range(0, 101), key=valeur)
print("meilleure dette :", meilleure)
```
```sortie
dette 0 : valeur 75.0 - action 15.0
dette 20 : valeur 79.0 - action 15.8
dette 50 : valeur 81.25 - action 16.25
dette 80 : valeur 79.0 - action 15.8
dette 100 : valeur 75.0 - action 15.0
meilleure dette : 50
```
:::

Remplace `impot=0.25` par `impot=0` : la meilleure dette devient $0$. Sans impôt, il ne reste que le mauvais côté de la balance.

:::attention
Dans la réalité, personne ne connaît la courbe des coûts de détresse. La théorie donne un raisonnement et un sens, pas un chiffre au million près. Des recettes stables et des biens faciles à revendre permettent plus de dette ; des clients qui comptent sur l'entreprise pour longtemps en permettent moins.
:::

:::point id=P5 type=nombre reponse="-1" unite="M€"
Exemple fictif, impôt de $30\ \%$. Une société envisage de porter sa dette perpétuelle de $40$ à $60$ M€. Ses coûts de détresse, en valeur d'aujourd'hui, passeraient de $6$ à $13$ M€. De combien sa valeur changerait-elle, en M€ ? Écris le signe moins si elle baisse.
:::

## Comme en entretien {#S6}

Avant toute réponse sur la dette, demande dans quel monde on se trouve : avec ou sans impôt, avec ou sans accidents, et pour combien de temps.

:::exemple titre="« Le rachat augmente le bénéfice par action. Il crée de la valeur ? »"
Une société (exemple fictif) finance un rachat par la dette, et son bénéfice par action gagne $20\ \%$.

--- solution ---

1. **Comment y penser.** Le bénéfice par action a un numérateur et un risque. On ne regarde que le premier.
2. Sans impôt ni détresse, le rendement exigé monte dans la même proportion : le cours ne bouge pas.
3. **À voix haute.** « Pas par ce mécanisme. Le bénéfice par action monte, mais chaque action est plus risquée. Une création de valeur viendrait de l'impôt évité, ou d'un rachat sous la vraie valeur, et il faudrait en retirer les coûts de détresse. »
:::

:::exemple titre="« Si Modigliani et Miller est faux en pratique, à quoi sert-il ? »"
--- solution ---

1. **Comment y penser.** C'est un point de repère, comme une chute sans frottement en physique.
2. **À voix haute.** « Il dit que la dette ne crée rien par elle-même. Quand quelqu'un affirme le contraire, je lui demande laquelle des conditions ne tient pas. S'il ne peut pas en nommer une, l'argument est faux. »
:::

:::exemple titre="« Pourquoi un fabricant de logiciels a-t-il souvent peu de dette ? »"
--- solution ---

1. **Comment y penser.** Compare les deux plateaux : bénéfices à protéger de l'impôt, et ce que l'on perdrait en cas de crainte.
2. **À voix haute.** « Sa valeur tient à des équipes et à la confiance de ses clients, qui partent vite si la société inquiète. Il n'a ni immeubles ni machines à revendre. Ses coûts de détresse montent donc dès les premiers millions de dette. »
:::

:::resume
- Bénéfice par action et ROE montent avec la dette si l'activité rapporte plus que $k_d$. Le risque monte aussi, comme $1 + \dfrac{D}{E}$.
- Monde 1 : $V_L = V_U$. On peut copier soi-même la dette de l'entreprise.
- Monde 1 : $k_e = k_0 + (k_0 - k_d) \dfrac{D}{E}$. Le coût moyen reste $k_0$.
- Monde 2 : $V_L = V_U + \tau D$, pour une dette éternelle et des bénéfices suffisants. $k_e$ gagne un facteur $1 - \tau$.
- Une dette remboursée vaut bien moins que $\tau D$ : demander d'abord « pendant combien de temps ? ».
- Monde 3 : on retire les coûts de détresse. La valeur monte, puis redescend.
:::

:::references
- [bma-corporate-finance] couvre : les propositions de Modigliani et Miller, l'économie d'impôt et la théorie du compromis, en anglais.
- [vernimmen] couvre : structure financière, effet de levier et coûts de faillite, présentation française.
- [mit-15-401] couvre : l'arbitrage et la valeur actuelle d'une rente perpétuelle, en anglais.
- [loreal-urd-2025] couvre : le coût de l'endettement financier du groupe en 2025.
:::
