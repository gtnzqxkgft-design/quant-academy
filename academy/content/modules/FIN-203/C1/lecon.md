## Un milliard avant midi {#S1}

:::presentation
Une facture de près de deux millions d'euros, un voisin de bureau qui la trouve trop chère, un virement qui part dans deux heures. Le montant est faux, mais pas pour la raison que l'on croit. Pour le prouver, il faut remonter au matin où l'État a vendu ce titre, puis suivre le papier de main en main, et finir par compter des jours.
:::

:::objectifs
- Servir les offres d'une adjudication, et calculer le prix limite et le prix moyen.
- Traduire un cours en euros, et choisir la bonne banque pour acheter ou pour vendre.
- Calculer le coupon couru et le montant exact d'une facture.
- Compter les jours et choisir la base qui convient au titre.
:::

Une **OAT** (obligation assimilable du Trésor) est un emprunt de l'État français : un nominal rendu à l'échéance, un coupon versé une fois par an.

:::definition id=def-adjudication titre="Vendre aux enchères"
Une **adjudication** est une vente de titres neufs aux enchères. Chaque banque remet un prix et un montant.

- On sert les offres du prix le plus haut au plus bas, jusqu'au montant voulu.
- Le **prix limite** est le dernier prix servi.
- Pour les OAT, chaque offre servie est payée à **son propre** prix.
- **Taux de couverture** : montant demandé divisé par montant vendu.
:::

L'**Agence France Trésor** organise ces ventes pour l'État, devant un groupe de banques, les spécialistes en valeurs du Trésor. Assureurs et fonds achètent ensuite, le plus souvent, à ces banques.

:::exemple titre="Une petite vente"
Exemple fictif. L'État vend $600$ M€. Offres : $103{,}20$ pour $200$ M€ ; $103{,}10$ pour $300$ M€ ; $103{,}00$ pour $400$ M€. Qui est servi, et à quel prix moyen ?

--- solution ---

1. Les deux premières offres prennent $500$ M€. La troisième reçoit les $100$ M€ qui restent. Prix limite : $103{,}00$.
2. Prix moyen : $(200 \times 103{,}20 + 300 \times 103{,}10 + 100 \times 103{,}00)/600 = 103{,}12$.
3. Taux de couverture : $900/600 = 1{,}5$.
:::

Un prix moyen de $103{,}12$ ne coûte rien de caché à l'acheteur : le coupon de ce titre dépasse ce que le marché exige ce jour-là, et il paie cet avantage d'avance.

:::point id=P1 type=nombre reponse="102.28" tolerance="0.004"
Exemple fictif. L'État vend $1\,200$ M€. Offres : $102{,}40$ pour $500$ M€ ; $102{,}25$ pour $450$ M€ ; $102{,}10$ pour $600$ M€ ; $101{,}95$ pour $700$ M€. Chaque offre servie paie son prix. Quel est le prix moyen, au centième ?
:::

## Trois prix au téléphone {#S2}

Le jour de l'adjudication, l'État reçoit l'argent : c'est le **marché primaire**. Ensuite, les propriétaires se revendent le titre entre eux : c'est le **marché secondaire**, et l'État n'y touche rien.

:::definition id=def-cotation titre="Lire un cours"
Un **cours** d'obligation s'exprime pour $100$ € de nominal.

Montant payé (hors coupon couru) $=$ nominal $\times$ cours $\div\ 100$.

Un cours sous $100$ : le titre coûte moins que ce qu'il rendra. Un cours de $100$ : il coûte exactement son nominal.
:::

Le nominal d'une OAT est de $1$ €. Celui d'une obligation d'entreprise peut être de $1\,000$ € ou de $100\,000$ €. Le cours se lit de la même façon dans tous les cas.

:::definition id=def-gre-a-gre titre="Négocier à deux"
Sur un marché **de gré à gré** (*over the counter*), acheteur et vendeur négocient directement, sans carnet d'ordres commun. Une banque affiche deux prix :

- celui auquel **elle achète** (*bid*), le plus bas ;
- celui auquel **elle vend** (*ask*), le plus haut.

L'écart entre les deux est sa **fourchette** (*bid-ask spread*).
:::

Le client achète au prix de vente de la banque, et vend à son prix d'achat. Il cherche donc le plus bas des prix de vente, ou le plus haut des prix d'achat. La fourchette paie la banque, qui répond tout de suite et garde le titre le temps de le revendre.

:::exemple titre="Deux appels"
Exemple fictif. Pour $4\,000\,000$ € de nominal, une banque achète à $99{,}62$ et vend à $99{,}70$. Une autre achète à $99{,}64$ et vend à $99{,}69$. Combien coûte un achat chez la meilleure ? Combien perd-on à revendre aussitôt à la même ?

--- solution ---

1. Prix de vente le plus bas : $99{,}69$. Montant : $4\,000\,000 \times 99{,}69/100 = 3\,987\,600$ €.
2. Elle rachète à $99{,}64$. Perte : $4\,000\,000 \times 0{,}05/100 = 2\,000$ €.
:::

:::point id=P2 type=nombre reponse="5834400" unite="€"
Exemple fictif, coupon couru ignoré. Ta mutuelle **achète** $6\,000\,000$ € de nominal. Orme achète à $97{,}18$ et vend à $97{,}25$. Tilleul achète à $97{,}21$ et vend à $97{,}24$. Cèdre achète à $97{,}19$ et vend à $97{,}27$. Combien paie-t-elle au mieux, en euros ?
:::

## Ce que tu dois au vendeur {#S3}

L'État verse le coupon entier au propriétaire du jour. Celui qui a vendu trois mois plus tôt ne reçoit rien de lui. L'acheteur le dédommage donc au moment de l'achat.

:::definition id=def-couru titre="Coupon couru, pied et plein"
Pour $100$ € de nominal :

- **coupon couru** (*accrued interest*) $=$ coupon $\times$ jours écoulés $\div$ jours de la période ;
- **prix pied de coupon** (*clean price*) : le prix affiché, sans le couru ;
- **prix plein coupon** (*dirty price*) $=$ pied $+$ couru : le prix payé.
:::

La période va du dernier coupon au suivant. Elle compte $365$ jours, ou $366$ quand elle contient un 29 février.

:::exemple titre="De l'écran au virement"
Exemple fictif. Une caisse achète $1\,000\,000$ € de nominal, coupon $2{,}92$ %, cours $98{,}70$. Le dernier coupon date de $50$ jours, la période en compte $365$.

--- solution ---

1. Couru : $2{,}92 \times 50/365 = 0{,}40$ € pour $100$ € de nominal.
2. Prix plein coupon : $98{,}70 + 0{,}40 = 99{,}10$.
3. Montant : $1\,000\,000 \times 99{,}10/100 = 991\,000$ €, dont $4\,000$ € pour le vendeur.
:::

:::attention
Le jour du coupon, le prix plein coupon baisse d'un seul coup. Rien n'est perdu : l'argent est passé du titre au compte. Le prix pied de coupon, lui, ne saute pas ce jour-là. C'est pourquoi les écrans l'affichent.
:::

:::point id=P3 type=nombre reponse="8380000" unite="€"
Exemple fictif. Ta mutuelle achète $8\,000\,000$ € de nominal d'une OAT au coupon de $2{,}92$ %, au cours de $103{,}15$. Le dernier coupon date de $200$ jours, la période en compte $365$. Combien vire-t-elle, en euros ?
:::

## L'année de 360 jours {#S4}

:::definition id=def-bases titre="La base de calcul"
La **base** (*day count convention*) fixe deux nombres : les jours comptés, et la longueur de l'année.

| Base | Jours comptés | Divisés par | Usage |
|---|---|---|---|
| exact/exact | jours réels | jours réels de la période | OAT |
| exact/360 | jours réels | $360$ | dépôts et titres courts en euros |
| 30/360 | $30$ par mois | $360$ | beaucoup d'obligations d'entreprises aux États-Unis |
:::

On compte les nuits : le jour du départ est exclu, celui du retour est inclus. Pour un achat de titres, le jour du retour est celui du **règlement**, souvent deux jours ouvrés après l'accord ; l'avis d'opéré donne la date.

:::propriete id=prop-base titre="Changer de base"
À intérêt égal, et pour un même nombre de jours réels :

taux en base $365$ $=$ taux en base $360$ $\times\ 365 \div 360$.

Quand les taux sont positifs, le taux affiché en exact/360 est le plus petit des deux.
:::

:::exemple titre="Un trimestre, trois horloges"
Exemple fictif. $6\,000\,000$ € à $2{,}40$ % du 8 mars au 8 juin 2027. Calcule l'intérêt dans les trois langues.

--- solution ---

1. Jours réels : $23 + 30 + 31 + 8 = 92$. Mois de $30$ jours : $3 \times 30 = 90$.
2. Exact/360 : $6\,000\,000 \times 0{,}024 \times 92/360 = 36\,800$ €.
3. 30/360 : avec $90$ jours, $36\,000$ €.
4. Exact/365 : $6\,000\,000 \times 0{,}024 \times 92/365 = 36\,295{,}89$ €.
:::

:::point id=P4 type=nombre reponse="80000" unite="€"
Exemple fictif. $9\,000\,000$ € sont placés à $3{,}20$ %, base exact/360, du 12 mars au 20 juin de la même année. Quel est l'intérêt, en euros ?
:::

## Comme en entretien {#S5}

Devant une facture d'obligation, quatre questions dans l'ordre. Le prix affiché est-il celui de la bonne colonne ? Depuis combien de nuits le vendeur attend-il ? Quelle base pour ce titre ? L'écart restant ressemble-t-il à une erreur connue ?

:::exemple titre="« Vos deux chiffres ne collent pas »"
Exemple fictif. Une banque annonce $24\,000$ € d'intérêt sur un dépôt de $4\,800\,000$ € à $3$ %, pendant $60$ jours. Ton tableur donne $23\,671{,}23$ €. Que dis-tu au téléphone ?

--- solution ---

1. **Comment y penser.** $4\,800\,000 \times 0{,}03 \times 60 = 8\,640\,000$. Divisé par $360$ : $24\,000$. Divisé par $365$ : $23\,671{,}23$. Seule la base change.
2. **À voix haute.** « Votre montant est juste : un dépôt en euros se compte sur trois cent soixante jours. Mon tableur divisait par trois cent soixante-cinq, je le corrige. »
:::

:::resume
- Adjudication : on sert du prix le plus haut au plus bas. Pour les OAT, chacun paie son prix. Le dernier prix servi est le prix limite.
- Marché primaire : l'argent va à l'emprunteur. Marché secondaire : il va au vendeur du titre.
- Un cours se lit pour $100$ € de nominal.
- On achète au prix de vente de la banque, on vend à son prix d'achat.
- Prix payé $=$ prix affiché $+$ coupon couru. Le couru rembourse au vendeur sa part du prochain coupon.
- Compter les nuits. OAT : exact/exact. Dépôts en euros : exact/360. Un taux sans sa base ne se compare pas.
:::

:::references
- [bkm-investments] couvre : l'émission des titres, les marchés primaire et secondaire, les prix des obligations et l'intérêt couru, en anglais.
- [mit-15-401] couvre : les obligations et leurs prix, en anglais.
- [cfa-programme] couvre : la place des marchés obligataires dans un programme professionnel, vue d'ensemble.
:::
