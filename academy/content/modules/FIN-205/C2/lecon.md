## Signer un prix {#S1}

:::presentation
Un négociant te propose un contrat sur de l'or : tu choisis ton côté, et l'un des deux te fait gagner $2\,000$ € à coup sûr. Pour le trouver, il faut savoir d'où sort un prix à terme. Tu vas le fabriquer toi-même, dans l'atelier d'une bijoutière prudente. Puis son neveu, moins prudent, ouvrira un compte, et tu tiendras le carnet de ses soirées.
:::

:::objectifs
- Calculer ce que rapporte un contrat à terme, avec le bon signe et la bonne unité.
- Calculer un prix à terme, et démontrer qu'il ne peut pas en être autrement.
- Monter l'opération qui gagne quand le prix affiché se trompe.
- Tenir un compte de marge soir après soir, et chiffrer un appel de marge.
- Mesurer un levier, et prévoir ce qui reste d'une couverture.
:::

Dans tout le chapitre, sauf mention contraire, on prête et on emprunte au même taux annuel, et on ignore les frais, les impôts et le coût du coffre.

:::definition id=def-gain titre="Le gain à l'échéance"
$F_0$ est le prix signé, $S_T$ le cours à l'**échéance**, la date prévue. Par unité :

- l'acheteur à terme (position longue, *long*) gagne $S_T - F_0$ ;
- le vendeur à terme (position courte, *short*) gagne $F_0 - S_T$.

On multiplie ensuite par la quantité, dans la même unité que le prix. À la signature, personne ne paie rien.
:::

L'acheteur perd au pire $F_0$ par unité, si le cours tombe à zéro. La perte du vendeur n'a pas de plafond : un cours peut toujours monter davantage.

:::point id=P1 type=nombre reponse="11500" unite="€"
Exemple fictif. Un négociant a **vendu** à terme $5$ kg d'or à $83{,}40$ € le gramme. À l'échéance, l'or vaut $81{,}10$ €. Que lui rapporte le contrat, en euros, avec le signe ?
:::

## Un prix à terme se fabrique {#S2}

:::propriete id=prop-prix-terme titre="Le prix à terme d'un actif sans revenu"
Soit $S_0$ le **cours au comptant** (*spot*), $r$ le taux annuel composé et $T$ la durée en années. Si l'actif ne verse rien et ne coûte rien à garder, le **prix à terme** (*forward price*) est

$$F_0 = S_0(1+r)^T.$$
:::

:::demonstration de=prop-prix-terme
**Idée.** Si le prix était différent, on gagnerait de l'argent sans mise et sans risque.

Supposons $F_0 > S_0(1+r)^T$. Aujourd'hui, on emprunte $S_0$, on achète l'actif et on signe une vente à terme : mise nulle. À l'échéance, on livre l'actif, on reçoit $F_0$ et on rend $S_0(1+r)^T$. Il reste $F_0 - S_0(1+r)^T > 0$, quel que soit $S_T$.

Supposons $F_0 < S_0(1+r)^T$. Aujourd'hui, on emprunte l'actif, on le vend $S_0$, on place l'argent et on signe un achat à terme : mise nulle. À l'échéance, le placement rend $S_0(1+r)^T$, on paie $F_0$, on reçoit l'actif et on le rend. Il reste $S_0(1+r)^T - F_0 > 0$, quel que soit $S_T$.

Dans les deux cas, tout le monde ferait la même opération : les achats et les ventes ramèneraient le prix. Il ne reste que l'égalité.
:::

Le cours futur n'apparaît nulle part. Un prix à terme n'est donc pas une prévision. Si beaucoup de gens attendent une hausse, ils achètent aujourd'hui : $S_0$ monte, et $F_0$ avec lui.

:::exemple titre="Neuf mois d'attente"
Exemple fictif. L'or est à $77$ € le gramme, le taux à $4$ % par an. Quel est le prix à terme à neuf mois ?

--- solution ---

1. $T = 9/12 = 0{,}75$ an.
2. $1{,}04^{0{,}75} \approx 1{,}029852$.
3. $F_0 = 77 \times 1{,}029852 \approx 79{,}30$ €.
:::

À l'envers, un prix à terme observé donne un taux, le **taux implicite** : $r = (F_0/S_0)^{1/T} - 1$.

:::attention
Cette formule suppose que l'actif ne rapporte rien en route. Une action verse souvent un dividende, une matière première coûte à stocker : le prix à terme change alors. Ces cas auront leur place dans un prochain module.
:::

:::point id=P2 type=nombre reponse="81.54" unite="€" tolerance="0.005"
Exemple fictif. L'or vaut $78$ € le gramme et le taux est de $3$ % par an. Quel est le prix à terme pour une livraison dans dix-huit mois, en euros par gramme ? Arrondis au centime.
:::

## Quand le prix affiché se trompe {#S3}

:::definition id=def-arbitrage titre="Arbitrage : deux montages, selon l'erreur"
Un **arbitrage** est une opération sans mise et sans risque qui gagne à coup sûr. Pour le trouver, calcule d'abord le prix fabriqué $S_0(1+r)^T$, puis compare.

- **Terme trop cher** : emprunter l'argent, acheter l'actif, vendre à terme. On livre l'actif et on rend l'emprunt.
- **Terme trop bon marché** : emprunter l'actif et le vendre (**vente à découvert**, *short selling*), placer l'argent, acheter à terme. On reçoit l'actif et on le rend.

Le gain par unité est l'écart entre les deux prix, touché à l'échéance.
:::

:::exemple titre="Un terme trop cher"
Exemple fictif. Or à $76$ €, taux $3$ %, terme à un an à $79{,}10$ €. Que gagne-t-on sur $4$ kg ?

--- solution ---

1. Prix fabriqué : $76 \times 1{,}03 = 78{,}28$ €. Le terme est trop cher.
2. On emprunte, on achète l'or, on vend à terme : $79{,}10 - 78{,}28 = 0{,}82$ € par gramme.
3. Sur $4\,000$ g : $3\,280$ €, dans un an.
:::

Dans la vraie vie, on emprunte plus cher qu'on ne place. Le prix juste devient alors une zone : en haut, $S_0$ capitalisé au taux d'emprunt ; en bas, $S_0$ capitalisé au taux de placement. À l'intérieur, aucun montage ne gagne. Les frais élargissent encore cette zone.

:::point id=P3 type=nombre reponse="880" unite="€"
Exemple fictif. L'or vaut $78$ € le gramme, le taux est de $3$ % par an. L'or livré dans un an cote $79{,}90$ €. Quel gain sûr peut-on obtenir sur $2$ kg, en euros, touché dans un an ?
:::

## Chaque soir, le carnet {#S4}

:::definition id=def-compte titre="Le compte de marge"
Un contrat de gré à gré (*forward*) se règle le plus souvent à l'échéance. Un contrat de marché (*future*) se règle chaque soir.

- **Dépôt de garantie** (*initial margin*) : la somme bloquée à l'ouverture.
- **Règlement quotidien** (*marking to market*) : le gain ou la perte du jour entre ou sort du compte.
- **Seuil d'appel** (*maintenance margin*) : le solde minimal.
- **Appel de marge** (*margin call*) : si le solde passe sous le seuil, il faut verser de quoi revenir au dépôt de départ. Sans versement, la position est fermée.
:::

Revenir au dépôt est une règle fréquente, pas une loi : chaque marché et chaque courtier publie la sienne.

:::methode titre="Une ligne par soir"
1. Variation du jour : quantité $\times$ (cours du soir $-$ cours de la veille). Signe contraire pour un vendeur.
2. Solde du soir : solde de la veille $+$ variation.
3. Solde sous le seuil ? Versement $=$ dépôt $-$ solde.
4. Contrôle à la fin : solde final $-$ total versé $=$ gain total du contrat.
:::

:::python
```python
def compte(cours, prix, quantite, depot, seuil):
    solde, verse, hier = depot, depot, prix
    for c in cours:
        solde += quantite * (c - hier)
        if solde < seuil:
            verse += depot - solde
            solde = depot
        hier = c
    return solde, verse

solde, verse = compte([77, 73, 75], 79, 1000, 7900, 5000)
print(solde, verse, solde - verse)
```

```sortie
9900 13900 -4000
```
:::

:::point id=P4 type=nombre reponse="2800" unite="€"
Exemple fictif. Un débutant achète un contrat : $1$ kg d'or à $84$ € le gramme. Dépôt $8\,400$ €, seuil d'appel $6\,300$ €. L'or cote $82{,}60$ € le premier soir et $81{,}20$ € le deuxième. Sous le seuil, il doit revenir au dépôt. Combien verse-t-il le deuxième soir, en euros ?
:::

## Dix fois plus vite {#S5}

:::definition id=def-levier titre="Le levier"
Le **levier** (*leverage*) est la valeur du contrat divisée par l'argent déposé. Résultat, en % du dépôt :

- acheteur : levier $\times$ variation du cours en % ;
- vendeur : le même nombre, signe contraire.
:::

Le levier se recalcule chaque soir avec le solde du moment. Après une perte, le solde fond plus vite que la valeur du contrat : le levier monte.

:::finance faits="spy_2025_min_pct,spy_2025_max_pct"
SPY est un fonds qui suit les grandes actions américaines. Le $4$ avril $2025$, il a perdu $5{,}85$ % en une séance ; le $9$ avril, il en a gagné $10{,}50$ %. Avec un levier de $10$, un acheteur aurait perdu $58{,}5$ % de son dépôt le premier jour. Un vendeur aurait perdu $105$ % du sien le second : plus que tout son dépôt.
:::

:::attention
Le dépôt n'est pas la perte maximale. C'est une avance. Une position à terme peut coûter plus que tout ce qui a été versé, et la différence reste due. Rien dans ce chapitre n'est une invitation à ouvrir un tel compte.
:::

:::point id=P5 type=nombre reponse="-30" unite="%"
Exemple fictif. Un contrat porte sur $90\,000$ € de cuivre. Un **vendeur** dépose $7\,500$ €. Dans la journée, le cours monte de $2{,}5$ %. Quel est son résultat, en % de son dépôt, avec le signe ?
:::

## Couvert, à la base près {#S6}

:::definition id=def-base titre="La base"
La **base** (*basis*) est le cours au comptant moins le prix à terme, le même jour. On la note $b = S - F$.

Celui qui possède le métal et a vendu à terme la même quantité gagne, par unité : base de fin $-$ base de départ.
:::

Pour le voir, additionne les deux morceaux : $(S_1 - S_0) + (F_0 - F_1) = (S_1 - F_1) - (S_0 - F_0)$. Les grands mouvements du cours ont disparu. Il reste le **risque de base** : l'incertitude sur le petit écart.

À l'échéance, livrer à terme ou livrer tout de suite revient au même : la base est nulle. Le détenteur de l'or gagne alors $F_0 - S_0$, connu dès le départ. C'est le rendement d'un placement au taux $r$.

:::exemple titre="Une base qui s'élargit"
Exemple fictif. $5$ kg achetés $75$ € le gramme, vendus à terme à $76{,}50$ €. Trois mois plus tard, le comptant est à $79$ € et le terme à $80{,}80$ €. Que rapporte l'ensemble ?

--- solution ---

1. Base de départ : $75 - 76{,}50 = -1{,}50$ €. Base de fin : $79 - 80{,}80 = -1{,}80$ €.
2. Variation : $-1{,}80 - (-1{,}50) = -0{,}30$ € par gramme.
3. Sur $5\,000$ g : $-1\,500$ €. Une petite perte, alors que le métal a pris $20\,000$ €.
:::

:::point id=P6 type=nombre reponse="2100" unite="€"
Exemple fictif. Un atelier a $3$ kg d'or achetés $79$ € le gramme, et les a vendus à terme à $80{,}60$ €. Deux mois plus tard, le comptant est à $73$ € et le terme à $73{,}90$ €. Il revend son or et rachète ses contrats. Que rapporte l'ensemble, en euros, avec le signe ?
:::

## Comme en entretien {#S7}

Trois réflexes. Devant un prix à terme : combien coûte la copie ? Devant une position : combien faut-il verser le pire soir ? Devant une couverture : que fait la base ?

:::exemple titre="« L'or vaut 75 €. Le terme à un an cote 78 €. Que me dit ce prix ? »"
Exemple fictif. Il n'y a ni frais, ni coût de coffre.

--- solution ---

1. **Comment y penser.** Ce n'est pas une prévision. $78/75 = 1{,}04$ : le prix contient un taux de $4$ %.
2. **À voix haute.** « Il me dit que le marché finance l'or à quatre pour cent. Si j'emprunte à moins, j'achète l'or et je le vends à terme ; sinon, il n'y a rien à faire. »
:::

:::resume
- Contrat à terme : rien à payer pour entrer. L'acheteur gagne $S_T - F_0$, le vendeur $F_0 - S_T$.
- $F_0 = S_0(1+r)^T$ pour un actif sans revenu : c'est le coût d'une copie, pas une prévision.
- Terme trop cher : acheter l'actif à crédit et vendre à terme. Trop bon marché : l'inverse, avec l'actif emprunté.
- Avec deux taux et des frais, le prix juste est une zone.
- Compte de marge : une ligne par soir. Sous le seuil, on revient au dépôt.
- Levier : valeur du contrat divisée par le dépôt. On peut perdre plus que le dépôt.
- Position couverte : il reste la variation de la base.
:::

:::references
- [hull-options] couvre : le prix à terme, l'arbitrage, les appels de marge et le risque de base, en anglais.
- [mit-15-401] couvre : les contrats à terme et leur prix, en anglais.
:::
