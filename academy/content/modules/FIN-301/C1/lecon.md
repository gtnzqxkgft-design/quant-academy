## L'or dans un an {#S1}

:::presentation
Un prix à terme est fixé aujourd'hui, pour une livraison plus tard. Il ne vient pas d'une prévision, mais d'un calcul : ce que coûte la garde, moins ce qu'elle rapporte. Le même raisonnement sert pour une action, un indice, une monnaie ou une tonne de blé.
:::

:::objectifs
- Calculer avec des intérêts continus.
- Trouver le prix à terme d'une action, d'une devise, d'une matière première.
- Construire l'arbitrage quand un prix s'écarte du calcul.
- Donner la valeur d'un contrat déjà signé.
:::

Tous les prix de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## L'argent en continu {#S2}

:::definition id=def-continu titre="Taux continu"
Avec un taux continu $r$ par an, une somme $C$ devient $C\,e^{rT}$ au bout de $T$ années. Dans l'autre sens, une somme $K$ reçue dans $T$ années vaut $K e^{-rT}$ aujourd'hui.
:::

D'où vient $e$ ? En versant les intérêts $n$ fois par an, on multiplie par $(1 + \frac{r}{n})^{n}$. Quand $n$ devient très grand, ce nombre tend vers $e^{r}$.

:::point id=P1 type=nombre reponse="1051.27" unite="€" tolerance="0.02"
1 000 € sont placés à 5 % par an, en continu, pendant un an. Combien à la fin ?
:::

## La recette du vendeur {#S3}

:::propriete id=prop-portage titre="Prix à terme sans revenu"
Pour un actif sans revenu et gratuit à garder, le prix à terme est $F = S\,e^{rT}$, où $S$ est le prix d'aujourd'hui.
:::

:::demonstration de=prop-portage
Supposons $F$ plus grand que $S\,e^{rT}$. On vend à terme, on emprunte $S$, on achète l'actif. À l'échéance, on livre, on encaisse $F$, on rembourse $S\,e^{rT}$ : le gain est certain, sans mise de départ. Tout le monde le ferait, et $F$ baisserait. Si $F$ est plus petit, on fait l'inverse : on vend l'actif, on place $S$, on achète à terme. La seule valeur sans gain gratuit est donc $S\,e^{rT}$.
:::

:::point id=P2 type=nombre reponse="41.22" unite="€" tolerance="0.01"
Une action sans dividende vaut 40 €. Taux continu : 3 %. Quel est son prix à terme pour dans un an ? (exemple fictif)
:::

## Et si l'action rapporte ? {#S4}

:::propriete id=prop-revenu titre="Prix à terme avec revenu"
Avec un revenu continu au taux $q$, le prix à terme est $F = S\,e^{(r - q)T}$. Avec un revenu connu, dont la valeur d'aujourd'hui est $D$, il est $F = (S - D)\,e^{rT}$.
:::

:::demonstration de=prop-revenu
Revenu continu : achète $e^{-qT}$ action, et réinvestis chaque dividende. Tu en as une entière à l'échéance. Le coût de départ est $S\,e^{-qT}$, à rembourser $S\,e^{-qT} e^{rT}$. Le prix sans gain gratuit est donc $S\,e^{(r-q)T}$. Revenu connu : le dividende rembourse une partie de l'emprunt, qui vaut $D$ aujourd'hui. Il reste $S - D$ à financer jusqu'à la fin.
:::

:::point id=P3 type=nombre reponse="3091.36" tolerance="0.05"
Un indice vaut 3 000 points. Taux : 4 %. Dividendes : 1 %. Quel est son prix à terme pour dans un an ? (exemple fictif)
:::

## Deux monnaies {#S5}

:::propriete id=prop-devise titre="Cours de change à terme"
Un euro vaut $S$ dollars. Avec un taux continu $r$ en dollars et $r'$ en euros, le cours à terme de l'euro est $F = S\,e^{(r - r')T}$ dollars.
:::

:::demonstration de=prop-devise
Un euro placé en euros devient $e^{r'T}$ euros, soit $F e^{r'T}$ dollars au cours à terme. Le même euro, changé tout de suite, devient $S\,e^{rT}$ dollars. Les deux chemins sont sans risque : ils doivent donner la même somme. Donc $F e^{r'T} = S\,e^{rT}$.
:::

:::point id=P4 type=nombre reponse="1.1222" tolerance="0.0002"
1 € vaut 1,10 dollar. Taux : 3 % en dollars, 1 % en euros. Quel est le cours à terme pour dans un an ? (exemple fictif)
:::

## Du cuivre et du blé {#S6}

:::propriete id=prop-matiere titre="Matière première"
Avec un coût de stockage $u$ et un rendement d'opportunité $y$, on écrit $F = S\,e^{(r + u - y)T}$. Le nombre $y$ mesure l'avantage d'avoir la marchandise sous la main.
:::

:::attention
Pour une matière première, l'arbitrage ne marche bien que dans un sens. On peut acheter du blé et le garder. Mais on ne peut pas vendre un blé que l'on n'a pas : quand il manque, $F$ peut rester bien en dessous.
:::

:::point id=P5 type=nombre reponse="208.16" unite="€" tolerance="0.02"
Une marchandise vaut 200 €. Taux : 3 %. Entrepôt : 5 % par an. Quel est le prix à terme pour dans six mois ? (exemple fictif)
:::

## Un prix qui se trompe {#S7}

:::propriete id=met-arbitrage titre="Les deux arbitrages"
Prix à terme trop haut : on vend à terme, on emprunte, on achète au comptant. Prix à terme trop bas : on achète à terme, on vend au comptant, on place l'argent. Le gain est l'écart entre le prix affiché et le prix calculé, moins les frais.
:::

:::point id=P6 type=nombre reponse="1.92" unite="€" tolerance="0.01"
Une action sans dividende vaut 100 €. Taux : 4 %. Le prix à terme affiché pour dans un an est de 106 €. Quel gain sûr ? (exemple fictif)
:::

## Six mois plus tard {#S8}

:::propriete id=prop-valeur titre="Valeur d'un contrat signé"
Un achat à terme signé à $K$ vaut $(F - K)\,e^{-rT}$, où $F$ est le prix à terme d'aujourd'hui pour la même date. Sans revenu, cela s'écrit aussi $S - K e^{-rT}$. Pour le vendeur, c'est l'opposé.
:::

:::demonstration de=prop-valeur
Vends aujourd'hui à terme, au prix $F$, pour la même date. À l'échéance, tu reçois l'actif au prix $K$ et tu le livres au prix $F$ : il reste $F - K$, à coup sûr. Cette somme vaut $(F - K)\,e^{-rT}$ aujourd'hui. Le nouveau contrat ne coûte rien à signer : l'ancien vaut donc cette somme.
:::

:::point id=P7 type=nombre reponse="4.90" unite="€" tolerance="0.01"
Tu as signé un achat à 60 €. Le prix à terme est maintenant de 65 €. Il reste un an, au taux continu de 2 %. Que vaut ton contrat ? (exemple fictif)
:::

## Comme un quant {#S9}

:::exemple titre="La question d'entretien"
« Une action vaut 100 €. Taux : 5 %. Je t'offre de l'acheter à terme à 100 € dans un an. Tu acceptes ? » (exemple fictif)

--- solution ---

1. **Le revenu.** Y a-t-il un dividende ? Je pose la question. Disons que non.
2. **Le calcul.** $100\,e^{0{,}05} \approx 105{,}13$ €.
3. **La décision.** 100 € est trop bas : j'accepte d'acheter à terme.
4. **La couverture.** Je vends l'action aujourd'hui, et je place les 100 €.
5. **Le gain.** 105,13 − 100 = 5,13 € par action, à coup sûr.
6. **La réserve.** Emprunter une action pour la vendre coûte un peu, et l'autre peut faire défaut.
:::

**Ton tour.** Cherche le cours d'un indice et celui de son contrat à terme. Calcule le rythme $\ln(F \div S) \div T$. Est-il plus petit que le taux d'intérêt ? Qu'en déduis-tu sur les dividendes ?

## Récapitulatif {#S10}

:::resume
- Un prix à terme est une recette, pas une prévision.
- Sans revenu : $S\,e^{rT}$.
- Un revenu fait baisser $F$, un coût le fait monter.
- Devise : on retire le taux de l'autre monnaie.
- Contrat signé : l'écart $F - K$, ramené à aujourd'hui.
:::

:::references
- [hull-options] couvre : la détermination des prix à terme et des prix des futures ; en anglais.
- [cfa-programme] couvre : une vue d'ensemble du thème des produits dérivés ; en anglais.
:::
