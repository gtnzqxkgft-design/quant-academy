## Ce que la ville a promis {#S1}

:::presentation
Une obligation est une file de versements écrite d'avance, avec une grosse somme au bout. Dans ce chapitre, tu en suis une, le titre n° $417$ de la ville de Montfaune, de l'échéancier jusqu'à la revente en cours d'année. Tu apprends à dire ce qu'elle vaut, à lire sa cote, et à calculer la somme exacte qui part de ton compte.
:::

:::objectifs
- Écrire l'échéancier d'une obligation à taux fixe et calculer son prix comme une somme de valeurs actuelles.
- Dire sans calcul si une obligation cote au-dessus ou en dessous de $100$, et démontrer le cas du pair.
- Passer du prix affiché au prix payé quand on achète entre deux coupons.
:::

Toutes les villes, tous les titres et tous les prix de ce chapitre sont fictifs. Quatre conventions valent partout. Un coupon est versé chaque année. Un seul taux sert pour toutes les dates. La ville paie ce qu'elle a promis. Les impôts, les frais et le délai de règlement sont ignorés.

:::definition id=def-echeancier titre="Échéancier d'une obligation à taux fixe"
L'**échéancier** est la liste datée de tout ce que l'emprunteur versera.

Pour un nominal $N$, un taux nominal $c$ et une échéance de $T$ années :

- le coupon vaut $C = c \times N$ ;
- on reçoit $C$ à la fin de chacune des années $1, 2, \dots, T-1$ ;
- on reçoit $C + N$ à la fin de l'année $T$.

Un **zéro-coupon** est le cas $C = 0$ : un seul versement, $N$, à la fin.
:::

Le dernier coupon et le nominal arrivent le même jour. C'est la ligne que l'on oublie le plus souvent, et c'est la plus lourde.

:::exemple titre="Le titre n° 417"
Exemple fictif. Nominal $1\,000$ €, taux nominal $3{,}5$ %. Il reste six ans, et le prochain coupon tombe dans un an.

--- solution ---
1. Coupon : $3{,}5$ % de $1\,000$ €, soit $35$ € par an.
2. Années $1$ à $5$ : $35$ € chaque année.
3. Année $6$ : $35 + 1\,000 = 1\,035$ €.
4. Total encore promis : $5 \times 35 + 1\,035 = 1\,210$ €. Ce total mélange six dates : il ne dit pas encore ce que le titre vaut.
:::

:::point id=P1 type=nombre reponse="1545" unite="€"
Exemple fictif. Un titre a un nominal de $1\,500$ €, un taux nominal de $3$ % et une échéance de huit ans, avec un coupon par an. Combien d'euros son détenteur reçoit-il la dernière année ?
:::

## Ce que valent ces promesses {#S2}

Un euro promis dans six ans vaut moins qu'un euro reçu aujourd'hui. Pour additionner les versements d'une obligation, il faut donc les ramener à la même date. Le taux qui sert à ce voyage n'est pas écrit sur le titre : c'est le **taux exigé** par le marché, aujourd'hui, pour cet emprunteur et cette durée.

:::definition id=def-prix titre="Prix d'une obligation"
Le **prix** d'une obligation est la somme des valeurs actuelles de tous ses versements, au taux exigé $r$ :
$$P = \frac{C}{1+r} + \frac{C}{(1+r)^2} + \dots + \frac{C + N}{(1+r)^T}.$$

Les coupons forment une rente. Juste après un coupon, avec $T$ années devant soi :
$$P = C \times A_T + \frac{N}{(1+r)^T}, \qquad A_T = \frac{1 - (1+r)^{-T}}{r}.$$
:::

$A_T$ est le facteur de rente du chapitre précédent : ce que valent aujourd'hui $T$ versements de $1$ €, le premier dans un an. Deux taux vivent donc dans la même formule. Le taux nominal $c$ fabrique le coupon ; il est écrit dans le contrat et ne bouge plus. Le taux exigé $r$ sert à ramener les sommes ; il change tous les jours.

:::exemple titre="Le prix du titre n° 417 à 5 %"
Exemple fictif. Le marché exige $5$ % par an.

--- solution ---
1. Facteur de rente : $A_6 = \frac{1 - 1{,}05^{-6}}{0{,}05} = 5{,}0757$.
2. Coupons : $35 \times 5{,}0757 = 177{,}65$ €.
3. Nominal : $1\,000 / 1{,}05^6 = 746{,}22$ €.
4. Prix : $177{,}65 + 746{,}22 \approx 923{,}86$ €, à un centime d'arrondi près.
:::

:::attention
Le prix n'est pas le total des versements promis. Payer $923{,}86$ € pour recevoir $1\,210$ € n'est pas un cadeau : c'est ce qu'il faut pour gagner $5$ % par an.
:::

:::definition id=def-cote titre="Cote"
Sur le marché, une obligation est cotée en **pourcentage du nominal**. Une cote de $92{,}386$ signifie : on paie $92{,}386$ € pour $100$ € de nominal.
$$\text{montant} = \text{nominal acheté} \times \frac{\text{cote}}{100}.$$
:::

La cote permet de comparer des titres de nominaux différents. Elle ne permet pas, à elle seule, de dire combien d'euros on paie. Dans la suite, les prix sont donnés pour $100$ de nominal, sauf mention contraire.

:::exemple titre="Vingt titres"
Exemple fictif. On achète $20$ titres de $1\,000$ € cotés $92{,}386$, juste après un coupon.

--- solution ---
1. Nominal acheté : $20 \times 1\,000 = 20\,000$ €.
2. Montant : $20\,000 \times 0{,}92386 = 18\,477{,}20$ €.
:::

:::point id=P2 type=nombre reponse="92.89" tolerance="0.03"
Exemple fictif, pour $100$ de nominal. Une obligation verse $4$ % par an pendant encore neuf ans, le prochain coupon dans un an. Le marché exige $5$ % par an. Quel est son prix, au centième ?
:::

:::point id=P3 type=nombre reponse="59250" unite="€"
Exemple fictif. On achète $12$ titres de $5\,000$ € de nominal, cotés $98{,}75$, juste après un coupon. Frais ignorés, combien d'euros paie-t-on en tout ?
:::

## Au pair, au-dessus, en dessous {#S3}

:::definition id=def-pair titre="Au pair, au-dessus, en dessous"
Une obligation qui cote $100$ est **au pair**. Elle est **au-dessus du pair** si sa cote dépasse $100$, **en dessous du pair** sinon.
:::

:::propriete id=prop-pair titre="La règle du pair"
À une date de coupon, juste après le versement, avec un seul taux exigé $r > 0$ :

- si $c = r$, le prix vaut $100$, quelle que soit la durée ;
- si $c > r$, le prix dépasse $100$ ;
- si $c < r$, le prix est inférieur à $100$.
:::

:::demonstration de=prop-pair
**Idée.** Ce que l'attente enlève au nominal, les coupons le rendent.

1. Avec $c = r$, le coupon vaut $C = rN$.
2. Les coupons valent $rN \times \frac{1 - (1+r)^{-T}}{r} = N - N(1+r)^{-T}$.
3. Le nominal ramené vaut $N(1+r)^{-T}$.
4. La somme est $N$. Les termes en $(1+r)^{-T}$ s'annulent, pour toute durée $T$.
5. Si $c \neq r$, on écrit $C = rN + (c - r)N$. La première partie donne $N$, la seconde est une rente de $(c-r)N$, du signe de $c - r$.
:::

La cinquième ligne donne mieux qu'un signe : elle donne le prix.

:::propriete id=prop-raccourci titre="Le raccourci"
À une date de coupon, pour $100$ de nominal, avec $c$ et $r$ en pourcentage :
$$P = 100 + (c - r) \times A_T.$$
:::

:::demonstration de=prop-raccourci
**Idée.** On compare le titre à un voisin qui serait au pair.

1. Un titre de coupon $r$ vaut $100$ : c'est la règle du pair.
2. Le nôtre verse $c - r$ de plus (ou de moins) chaque année, et le même nominal.
3. Cette différence est une rente de $T$ versements : elle vaut $(c - r) \times A_T$ aujourd'hui.
:::

:::exemple titre="Trois villes voisines"
Exemple fictif, pour $100$ de nominal. Huit ans, taux exigé $3$ %, $A_8 = 7{,}0197$.

--- solution ---
1. Coupon de $3$ % : $100$.
2. Coupon de $5$ % : $100 + 2 \times 7{,}0197 = 114{,}04$.
3. Coupon de $2$ % : $100 - 7{,}0197 = 92{,}98$.
:::

:::attention
Payer $114{,}04$ un titre remboursé $100$ n'est pas une perte. Les $14{,}04$ achètent des coupons plus gros que ce que le marché exige. À l'inverse, payer $92{,}98$ n'est pas un cadeau : les coupons sont trop petits.
:::

Si le taux exigé ne change pas, l'écart avec $100$ fond à mesure que l'échéance approche : il reste de moins en moins de coupons trop gros ou trop petits. Au dernier jour, juste après le dernier coupon, il ne reste que le nominal.

:::point id=P4 type=nombre reponse="500" unite="€"
Exemple fictif. Un titre de $500$ € de nominal, à coupon annuel de $3$ %, vient de verser un coupon. Il lui reste quatorze ans. Le marché exige $3$ % par an. Combien d'euros vaut-il ?
:::

## Acheter entre deux coupons {#S4}

La ville verse le coupon entier à celui qui détient le titre le jour dit. Si le titre a changé de mains pendant l'année, l'ancien détenteur a attendu pour rien, sauf si l'acheteur le paie.

:::definition id=def-couru titre="Coupon couru"
Le **coupon couru** est la part du prochain coupon déjà gagnée par le vendeur :
$$\text{couru} = C \times \frac{j}{365},$$
où $j$ est le nombre de jours écoulés depuis le dernier coupon.
:::

On compte ici une année de $365$ jours. D'autres marchés comptent autrement ; la convention est écrite dans le contrat.

:::definition id=def-pied-plein titre="Prix pied de coupon, prix plein coupon"
Le **prix plein coupon** est ce que l'acheteur verse. Le **prix pied de coupon** est ce que l'écran affiche :
$$\text{prix plein coupon} = \text{prix pied de coupon} + \text{couru}.$$
:::

Le prix plein coupon a un sens direct : c'est la valeur actuelle, ce jour-là, de tout ce que le titre versera encore. Pour le trouver, on prend la valeur juste après le dernier coupon et on la fait avancer de $\frac{j}{365}$ d'année au taux exigé.

:::exemple titre="Le titre n° 417, 146 jours plus tard"
Exemple fictif. Juste après le dernier coupon, le titre valait $923{,}86$ €. Le marché exige toujours $5$ %.

--- solution ---
1. Fraction d'année : $146 / 365 = 0{,}4$.
2. Prix plein coupon : $923{,}86 \times 1{,}05^{0{,}4} = 942{,}07$ €.
3. Couru : $35 \times 0{,}4 = 14$ €.
4. Prix pied de coupon : $942{,}07 - 14 = 928{,}07$ €, soit une cote de $92{,}807$.
:::

Le matin du coupon, le prix plein coupon tombe du montant du coupon. Le détenteur n'a rien perdu : l'argent est passé du titre à son compte. Le prix pied de coupon efface ce saut ; c'est pour cela qu'on l'affiche.

:::attention
La règle du pair vaut à une date de coupon. Entre deux coupons, un titre dont le coupon égale le taux exigé affiche un prix très légèrement inférieur à $100$, parce que le couru se compte jour par jour, sans intérêts composés.
:::

:::point id=P5 type=nombre reponse="36" tolerance="0.01" unite="€"
Exemple fictif. Un titre verse un coupon de $45$ € par an. On le vend $292$ jours après le dernier coupon, dans une année de $365$ jours. Quel est le coupon couru, en euros ?
:::

:::point id=P6 type=nombre reponse="102.3" tolerance="0.01"
Exemple fictif, pour $100$ de nominal. L'écran affiche $101{,}30$ pied de coupon. Le titre verse $2{,}5$ % par an et le dernier coupon date de $146$ jours, dans une année de $365$ jours. Quel est le prix plein coupon ?
:::

## Comme en entretien {#S5}

On te donnera rarement tous les nombres dans l'ordre. Commence par écrire la file des versements. Compare le coupon au taux exigé avant de calculer : tu sauras de quel côté de $100$ tu dois tomber. Demande ensuite si l'on est à une date de coupon. Le calcul vient en dernier.

:::exemple titre="Deux files identiques, deux prix"
Exemple fictif, pour $100$ de nominal, même ville, même échéance, coupons versés le même jour. Un titre sans coupon cote $80$, un titre à $4$ % cote $112$, un titre à $2$ % cote $95$.

--- solution ---
1. Une moitié du premier et une moitié du deuxième versent $2$ par an, puis $100$.
2. C'est exactement la file du troisième titre.
3. La copie coûte $80 / 2 + 112 / 2 = 96$. Le titre à $2$ % coûte $95$ : il est trop bas par rapport aux deux autres.
4. Aucun taux exigé n'a servi.
:::

Ici, le marché t'a donné le taux exigé. Souvent, tu ne verras que le prix, et il faudra retrouver le taux : c'est le chapitre suivant.

:::resume
- Une obligation est une file : des coupons $C$, puis $C + N$ le dernier jour.
- Prix, juste après un coupon : $P = C \times A_T + N / (1+r)^T$, au taux exigé $r$.
- La cote est un pourcentage du nominal, pas un nombre d'euros.
- À une date de coupon : $P = 100 + (c - r) \times A_T$. Coupon égal au taux exigé : au pair.
- Couru : $C \times j / 365$. Prix payé : prix affiché plus couru.
- Prix plein coupon : la valeur du dernier coupon, avancée de $j / 365$ d'année au taux exigé.
:::

:::references
- [openstax-finance] couvre : l'échéancier et le prix d'une obligation, les titres au-dessus et en dessous du pair ; manuel gratuit, en anglais.
- [mit-15-401] couvre : le prix d'une obligation comme somme de valeurs actuelles et le raisonnement par copie de flux ; cours gratuit, en anglais.
- [bkm-investments] couvre : le coupon couru, les prix pied et plein coupon ; ouvrage payant, en anglais.
:::
