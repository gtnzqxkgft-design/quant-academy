## Belle semaine, vraiment ? {#S1}

:::presentation
Chaque vendredi, un analyste débutant note cinq prix dans un carnet et regarde ce que sont devenues ses positions fictives. Son collègue Basile va plus vite : « Le titre prend $2$ %, on gagne $91$ €. » Le titre a bien pris $2$ %. Le gain est pourtant onze fois plus petit. Ce chapitre montre où sont passés les autres euros, puis comment l'expliquer en deux phrases, sans jouer au devin.
:::

:::objectifs
- Calculer le résultat d'une position d'un vendredi à l'autre, en euros.
- Séparer l'effet du prix, l'effet du change et le produit des deux.
- Dire qui gagne et qui perd quand un cours, un taux ou un prix bouge.
- Écrire un commentaire qui donne un fait, une cause et un risque, sans prédiction.
:::

Tous les exemples sont fictifs, sauf le bloc sur l'année 2025. On ignore les frais, les impôts et, sauf mention, les dividendes. Une **position**, c'est ce que l'on détient ou ce que l'on doit. Le cours $S$ se lit en dollars pour un euro : $S_0$ au départ, $S_1$ à l'arrivée. Quand $S$ monte, l'euro monte.

:::definition id=def-valeur titre="La valeur en euros, à une date"
Pour $n$ titres au prix $P$ en dollars, avec un cours $S$ :

$$V = \frac{n \times P}{S}$$

Le prix et le cours doivent être relevés **à la même date et à la même heure**. Le **résultat** de la semaine est la valeur d'arrivée moins la valeur de départ.
:::

On divise par le cours, parce qu'il dit combien de dollars il faut pour un euro. Ici, il en faut plus d'un : le nombre d'euros est plus petit que le nombre de dollars.

:::exemple titre="Deux photos de la même position"
Exemple fictif : $100$ titres. Vendredi dernier, $50$ dollars et un euro à $1{,}10$. Ce vendredi, $51$ dollars et $1{,}12$.

--- solution ---

1. Départ : $100 \times 50 / 1{,}10 = 4\,545{,}45$ €.
2. Arrivée : $100 \times 51 / 1{,}12 = 4\,553{,}57$ €.
3. Résultat : $+8{,}12$ €, soit $+0{,}18$ %, alors que le titre a pris $2$ %.
:::

:::attention
Un prix relevé à $22$ h et un cours relevé à $16$ h ne vont pas ensemble. Si l'euro a pris un demi-centime entre les deux, le signe du résultat peut changer. Note l'heure à côté de chaque nombre.
:::

:::point id=P1 type=nombre reponse="-120" unite="€"
Exemple fictif : $50$ titres passent de $66$ à $72$ dollars, un euro de $1{,}10$ à $1{,}25$ dollar. Quel est le résultat en euros, avec son signe ?
:::

## Deux moteurs {#S2}

Une position en dollars a deux moteurs : le prix du titre, et la valeur du dollar. Pour savoir ce que fait l'un, on arrête l'autre.

:::definition id=def-effets titre="Effet du prix, effet du change"
**Effet du prix** : ce que l'on aurait gagné si le prix avait bougé et si le cours était resté à $S_0$ :

$$\frac{n\,(P_1 - P_0)}{S_0}$$

**Effet du change** : ce que l'on aurait gagné si le cours avait bougé et si le prix était resté à $P_0$ :

$$\frac{n\,P_0}{S_1} - \frac{n\,P_0}{S_0}$$
:::

Des dollars posés sur un compte n'ont que le second moteur. Une action cotée en euros n'a que le premier.

:::propriete id=prop-dollar titre="Ce que fait le dollar quand l'euro monte"
Un dollar vaut $1/S$ euro. Sa variation, notée $c$, est donc :

$$c = \frac{1/S_1}{1/S_0} - 1 = \frac{S_0}{S_1} - 1$$

Si l'euro monte de $25$ %, le dollar perd $20$ %, et non $25$ %.
:::

:::demonstration de=prop-dollar
**Idée.** Une variation, c'est arrivée sur départ, moins un.

1. Départ : un dollar vaut $1/S_0$ euro. Arrivée : $1/S_1$ euro.
2. Arrivée sur départ : $\dfrac{1/S_1}{1/S_0} = \dfrac{S_0}{S_1}$. L'ancien cours passe en haut.
3. Si $S_1 = 1{,}25\,S_0$, ce quotient vaut $1/1{,}25 = 0{,}80$ : le dollar a perdu $20$ %.
:::

:::exemple titre="La hausse qu'il faut pour ne rien perdre"
Exemple fictif : un euro passe de $1{,}20$ à $1{,}26$ dollar. De combien un titre américain doit-il monter pour valoir autant en euros ?

--- solution ---

1. Un dollar est multiplié par $1{,}20 / 1{,}26$.
2. Il faut multiplier le prix par l'inverse : $1{,}26 / 1{,}20 = 1{,}05$.
3. Le titre doit prendre $5$ %, autant que l'euro.
:::

:::point id=P2 type=nombre reponse="200" unite="€"
Exemple fictif : $80$ titres gagnent chacun $3$ dollars, pendant qu'un euro passe de $1{,}20$ à $1{,}25$ dollar. Quel est l'effet du prix seul, en euros ?
:::

## Le petit coin du rectangle {#S3}

Pour la position de $100$ titres, le prix apporte $90{,}91$ € et le change retire $81{,}17$ €. Il devrait rester $9{,}74$ €. Les deux photos disent $8{,}12$ €. Il manque $1{,}62$ € : les $100$ dollars gagnés sont eux aussi des dollars, et le dollar a baissé.

:::propriete id=prop-decomposition titre="Prix, change et produit des deux"
Avec $r = \dfrac{P_1}{P_0} - 1$ la variation du prix en dollars et $c = \dfrac{S_0}{S_1} - 1$ celle du dollar en euros, le rendement en euros est :

$$r_{\text{EUR}} = r + c + r\,c$$
:::

:::demonstration de=prop-decomposition
**Idée.** Une valeur en euros est un produit de trois nombres, et deux d'entre eux bougent.

1. Valeur en euros = nombre de titres × prix en dollars × valeur d'un dollar en euros.
2. Le nombre de titres ne change pas. Le prix est multiplié par $1 + r$, la valeur d'un dollar par $1 + c$.
3. Donc $V_1 = V_0\,(1 + r)(1 + c)$.
4. Le rendement en euros vaut $\dfrac{V_1}{V_0} - 1 = (1 + r)(1 + c) - 1$.
5. On développe : $1 + r + c + rc - 1 = r + c + rc$.

Sur un rectangle dont la largeur est le prix et la hauteur la valeur d'un dollar, $r$ et $c$ donnent deux bandes, et $rc$ le petit coin où elles se croisent, en part de l'aire de départ.
:::

Tu as peut-être déjà vu la même règle sous une autre forme : $1 + r_{\text{EUR}} = (1 + r)/(1 + s)$, où $s$ est la variation de l'euro. Le lien tient en une ligne : $1 + c = 1/(1 + s)$.

:::finance faits="spy_var_2025_pct,eurusd_fin_2024,eurusd_fin_2025,eurusd_var_2025_pct,spy_var_2025_eur_pct"
En 2025, le fonds SPY, qui suit l'indice américain S&P 500, a pris $17{,}72$ % en dollars, dividendes réinvestis compris. Un euro est passé de $1{,}0406$ à $1{,}1747$ dollar : $+12{,}89$ %. Le dollar a donc perdu $1 - 1{,}0406/1{,}1747 = 11{,}42$ % en euros. Le produit des deux retire encore $2{,}02$ points. Total en euros : $17{,}72 - 11{,}42 - 2{,}02 = 4{,}28$ %. Ces nombres décrivent une année passée. Ils ne disent rien des suivantes.
:::

Sur une semaine ordinaire, le produit pèse quelques centièmes de point. Sur une année agitée, il compte en points entiers.

:::point id=P3 type=nombre reponse="0.7" unite="%"
Exemple fictif : un titre prend $6$ % en dollars, le dollar perd $5$ % en euros. Quel est le rendement en euros, en %, avec son signe ?
:::

## Un total, deux tableaux {#S4}

Deux personnes décomposent la même semaine. Elles trouvent le même total, mais pas le même effet du change. Avant de chercher une faute, on demande où chacune a rangé le produit.

:::definition id=def-convention titre="Où ranger le produit ?"
Trois lignes : prix, change, produit. Ou deux lignes : on range le produit avec le change, c'est-à-dire qu'on calcule l'effet du change **au nouveau prix**. Pour $100$ titres, le change vaut alors $-81{,}17$ ou $-82{,}79$ €. Le total est le même. On pourrait aussi le ranger avec le prix, compté alors au nouveau cours : $+89{,}29$ au lieu de $+90{,}91$ €. Dans ce chapitre, le produit a sa ligne ; au bureau, écris la convention sous le tableau.
:::

:::point id=P6 type=nombre reponse="-126" unite="€"
Exemple fictif. Un tableau à trois lignes : prix $+300$ €, change $-120$ €, produit $-6$ €. Ta responsable n'en veut que deux, avec le produit rangé dans le change. Quel nombre écris-tu à la ligne « change », avec son signe ?
:::

## Cinq prix, un vendredi {#S5}

Le carnet tient en cinq lignes : un indice d'actions, un taux, l'euro en dollars, le pétrole, et un cinquième prix au choix. À chaque ligne, une question : **qui gagne, qui perd ?**

:::definition id=def-points titre="Points et points de base"
La variation d'un taux est une **différence**, en points. De $2{,}50$ % à $2{,}60$ %, il gagne $0{,}10$ point. Un point vaut $100$ **points de base** : ici, $10$ points de base. Un prix, lui, varie en %.
:::

:::definition id=def-sens titre="Le sens d'une position"
1. Que détient-on, ou que doit-on ? Dans quelle monnaie ?
2. Si l'on attend des dollars, une hausse de l'euro fait perdre. Si l'on doit des dollars, elle fait gagner.
3. Vendre des euros contre des dollars, c'est détenir des dollars : retour à la ligne 2.
4. Pour une obligation à taux fixe déjà émise, une hausse des taux fait baisser le prix.
5. Si le montant est écrit d'avance dans ta monnaie et n'a pas de prix de marché (un loyer, un compte, une mensualité fixe), rien ne bouge.
:::

:::exemple titre="Un portefeuille qui perd quand l'indice monte"
Exemple fictif. L'indice gagne $1$ %. Dans le portefeuille : $100$ titres américains ($+8{,}12$ €), $2\,000$ dollars et dix obligations en euros de $1\,000$ € de nominal, qui passent de $99{,}0$ à $98{,}6$ % de ce nominal (la somme remboursée à la fin ; intérêts de la semaine ignorés). Un euro passe de $1{,}10$ à $1{,}12$ dollar.

--- solution ---

1. Dollars : $2\,000 / 1{,}12 - 2\,000 / 1{,}10 = -32{,}47$ €.
2. Obligations : $10 \times 1\,000 \times (0{,}986 - 0{,}990) = -40$ €.
3. Total : $8{,}12 - 32{,}47 - 40 = -64{,}35$ €. L'indice ne contient ni ces dollars, ni ces obligations.
:::

:::point id=P4 type=nombre reponse="-25" unite="points"
Exemple fictif : un taux passe de $3{,}15$ % à $2{,}90$ %. Quelle est sa variation, en points de base, avec son signe ?
:::

## Deux phrases et un risque {#S6}

Un commentaire juste peut être inutile : « Les marchés ont été agités. » Un commentaire utile se vérifie, explique, puis dit ce qui pourrait encore faire mal.

:::definition id=def-phrases titre="Un fait, une cause, un risque"
1. **Fait** : le résultat, en euros, avec les deux dates.
2. **Cause** : le moteur principal et sa part, en euros. La somme des parts redonne le résultat.
3. **Risque** : ce que coûterait un mouvement de plus. Le verbe est au conditionnel.
4. Relis et barre toute phrase qui dit ce qu'un prix **va** faire.
:::

:::attention
Décomposer une perte passée ne prédit rien. Trois semaines de baisse du dollar ne disent pas ce que fera la quatrième. Garder ou vendre dépend du risque que l'on accepte.
:::

:::point id=P5 type=ensemble forme=numeros reponse="{1 ; 3 ; 5}"
Exemple fictif. Cinq phrases d'un brouillon, un vendredi soir :

1. La position a perdu $40$ € depuis vendredi dernier.
2. L'euro est trop faible en ce moment.
3. Un euro valait $1{,}12$ dollar aujourd'hui à $16$ h.
4. Le pétrole va remonter la semaine prochaine.
5. Nous détenons $2\,000$ dollars.

Lesquelles sont des **faits**, vérifiables ce soir ? Écris les numéros.
:::

## Comme en entretien {#S7}

On te donnera un titre, deux dates, deux prix et deux cours. Commence par le total : deux photos, une soustraction. Sépare ensuite, et vérifie que la somme des morceaux redonne le total. Finis par une phrase.

:::exemple titre="Vendeur d'euros"
Exemple fictif. Une société a vendu $300\,000$ € contre des dollars à $1{,}20$. L'euro vaut maintenant $1{,}25$ dollar. Gagne-t-elle ou perd-elle ?

--- solution ---

1. **Comment y penser** : vendre des euros, c'est tenir des dollars, ici $360\,000$. Si l'euro monte, ils rachètent moins d'euros.
2. $360\,000 / 1{,}25 = 288\,000$ € : il en manque $12\,000$.
3. **À voix haute** : « Elle a vendu des euros et l'euro a monté : elle perd $12\,000$ €. »
:::

:::resume
- Valeur en euros : nombre × prix en dollars, divisé par le cours, à la même date et à la même heure.
- Effet du prix : le cours figé. Effet du change : le prix figé. Le produit des deux ferme le compte.
- $r_{\text{EUR}} = r + c + rc$, avec $c = S_0/S_1 - 1$ : l'euro qui monte, c'est le dollar qui baisse.
- Le produit peut se ranger avec le change ou à part : on écrit la convention.
- Un taux varie en points, un prix en %.
- Un commentaire : un fait, une cause, un risque. Pas de prédiction.
:::

:::references
- [bce-change] couvre : les cours de référence de l'euro, publiés vers 16 h les jours ouvrés, pour information ; en anglais.
- [openstax-finance] couvre : le risque de change, en anglais.
:::
