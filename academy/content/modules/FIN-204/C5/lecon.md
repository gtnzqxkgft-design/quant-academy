## Une affaire trop belle {#S1}

:::presentation
Un mardi matin, les taux américains montent par surprise. Un ami appelle un chantier de voiliers : emprunter en euros à $3$ %, placer en dollars à $5$ %, bloquer le retour. « Deux pour cent, sans risque. » S'il avait raison, toutes les banques du monde le feraient avant midi. Ce chapitre suit l'argent autour de cette boucle, puis il ouvre la boucle : que se passe-t-il quand rien n'est promis, et comment un pays entier fait-il pour boucler ses comptes ?
:::

:::objectifs
- Lire une cotation dans les deux sens et fabriquer un cours croisé.
- Démontrer et utiliser la parité couverte : le cours à terme se calcule.
- Repérer un arbitrage, et choisir le bon sens.
- Dire ce que supposent la parité non couverte et la parité des pouvoirs d'achat, et où elles échouent.
- Lire une balance des paiements, et dire à quoi un pays renonce en fixant son change.
:::

:::definition id=def-cotation titre="La cotation d'une monnaie"
**EUR/USD** $= 1{,}25$ : un euro vaut $1{,}25$ dollar. La première monnaie est l'unité ; la seconde se compte. Le prix d'**une** unité étrangère dans ta monnaie est une cotation **directe** (« à l'incertain »). Ce que vaut **une** unité de ta monnaie ailleurs est une cotation **indirecte** (« au certain »).
:::

Dans tout le module, $S$ et $F$ comptent des dollars pour un euro. Pour un Européen, EUR/USD est donc une cotation indirecte ; pour un Américain, c'est une cotation directe. Le nombre est le même, seul le lecteur change. Dans l'autre sens, on inverse : $1/1{,}25 = 0{,}80$ euro pour un dollar.

:::attention
Si l'euro gagne $25$ % face au dollar, le dollar ne perd pas $25$ % face à l'euro. Il passe de $1$ à $1/1{,}25 = 0{,}80$ : il perd $20$ %.
:::

Un **cours croisé** relie deux monnaies en passant par une troisième. On écrit les unités et on barre celle qui gêne.

:::exemple titre="Une livre, un franc"
Exemple fictif. GBP/USD $= 1{,}30$ (dollars pour une livre) et USD/CHF $= 0{,}85$ (francs suisses pour un dollar). Combien de francs vaut une livre ?

--- solution ---

1. Des dollars par livre, fois des francs par dollar : les dollars se barrent.
2. $1{,}30 \times 0{,}85 = 1{,}105$ franc pour une livre.
:::

:::point id=P1 type=nombre reponse="1.62"
Exemple fictif. EUR/USD $= 1{,}20$ et USD/CAD $= 1{,}35$ (dollars canadiens pour un dollar américain). Combien de dollars canadiens vaut un euro ?
:::

## Le seul prix possible {#S2}

:::definition id=def-terme titre="Au comptant, à terme"
**Au comptant** (*spot*), noté $S$ : on échange maintenant. **À terme** (*forward*), noté $F$ : on se promet ce matin un cours et une date, et l'argent change de mains ce jour-là. $F$ se lit comme $S$ : des dollars pour un euro.
:::

Au comptant, l'argent est en pratique livré quelques jours plus tard, en général deux. Le calcul n'en tient pas compte.

:::propriete id=prop-parite-couverte titre="La parité des taux d'intérêt couverte"
Avec $S$ et $F$ en dollars pour un euro, et $i_{\text{USD}}$ et $i_{\text{EUR}}$ les taux sur la même durée, sans frais : $F = S\,\frac{1+i_{\text{USD}}}{1+i_{\text{EUR}}}$.
:::

:::demonstration de=prop-parite-couverte
**Idée.** Faire le tour avec un euro emprunté. Si quelque chose restait à la fin, tout le monde ferait la boucle.

1. On emprunte $1$ euro : il faudra en rendre $1+i_{\text{EUR}}$.
2. On le change : on a $S$ dollars.
3. On les place : on a $S\,(1+i_{\text{USD}})$ dollars à la fin.
4. On revient au cours promis au départ : $\frac{S\,(1+i_{\text{USD}})}{F}$ euros.
5. Tout est connu dès le départ, donc sans risque. S'il restait de l'argent, la boucle serait gratuite ; s'il en manquait, la boucle inverse le serait.
6. Sans argent gratuit, $\frac{S\,(1+i_{\text{USD}})}{F} = 1+i_{\text{EUR}}$, et l'on isole $F$.
:::

Pour deux monnaies quelconques, $F = S\,\frac{1+i_d}{1+i_e}$ : $d$ est la monnaie **comptée**, $e$ celle dont on prend **une unité**. Inverser les deux taux est l'erreur la plus fréquente. Pour la voir, une seule question suffit : la monnaie qui rapporte le plus vaut-elle bien **moins** à terme ?

:::exemple titre="Six mois"
Exemple fictif. $S = 1{,}14$. Taux annuels : $2$ % en euros, $6$ % en dollars. Durée : $180$ jours sur une année de $360$, intérêts simples. Quel est le terme ?

--- solution ---

1. Sur six mois, l'euro grossit de $1$ % et le dollar de $3$ %.
2. $F = 1{,}14 \times \frac{1{,}03}{1{,}01} \approx 1{,}1626$.
3. L'écart est de $0{,}0226$, soit $226$ points de change. L'euro est **en report** (il vaut plus à terme), le dollar **en déport**.
:::

:::attention
Le terme n'est pas une prévision. Il contient le cours du jour et deux taux, aucune opinion.
:::

:::point id=P2 type=nombre reponse="1.24"
Exemple fictif. $S = 1{,}28$ dollar pour un euro. Taux à un an : $4$ % en euros, $0{,}75$ % en dollars. Quel est le cours à terme à un an ?
:::

:::definition id=def-arbitrage titre="L'arbitrage"
Un **arbitrage** est un gain certain, sans mise et sans risque. Si une banque cote un terme **trop bas**, on lui achète l'euro à terme : on emprunte des euros et on place en dollars. S'il est **trop haut**, on lui vend l'euro à terme : on emprunte des dollars et on place en euros.
:::

Tout le monde s'y met, et l'écart se referme vite. En pratique, il peut rester un petit écart : la banque achète un peu moins cher qu'elle ne vend, un emprunt coûte plus qu'un placement ne rapporte, et le crédit n'est pas illimité. Un écart plus petit que ces frais n'est pas un arbitrage.

:::point id=P3 type=nombre reponse="8.5" unite="k€"
Exemple fictif. $S = 1{,}16$. Taux à un an : $1{,}5$ % en euros, $5$ % en dollars. Une banque cote le terme à $1{,}19$. Tu empruntes $1$ million d'euros, tu les places en dollars et tu reviens au terme coté. Que te reste-t-il une fois l'emprunt remboursé, en milliers d'euros, au dixième ?
:::

## Et sans filet ? {#S3}

:::definition id=def-portage titre="Le portage"
On emprunte la monnaie au taux bas, on place dans celle au taux haut, et on **ne bloque pas** le retour. En anglais : *carry trade*. Si le cours ne bouge pas, on gagne l'écart des taux.
:::

On perd de l'argent dès que la monnaie du placement baisse plus que l'écart des taux. Le cours où le gain s'annule est exactement le terme $F$. La boucle est donc la même que tout à l'heure, à un détail près : le cours du retour n'est connu qu'à la fin.

:::definition id=def-parite-non-couverte titre="La parité non couverte"
C'est l'**hypothèse** que la monnaie au taux élevé baisse, **en moyenne**, juste assez pour effacer l'écart des taux. Le cours attendu est alors égal au terme $F$.
:::

La parité couverte tient parce que des arbitragistes la font tenir. La parité non couverte, personne ne peut la faire respecter : pour en profiter, il faut prendre un risque. Et les données la contredisent souvent. Des monnaies à taux élevé ont baissé moins que prévu pendant des années, et le portage a rapporté. Puis elles ont chuté d'un coup.

:::exemple titre="La moyenne et la chute"
Exemple fictif. Un portage gagne $3$ % par an pendant cinq ans, puis perd $14$ % la sixième année. Que reste-t-il ?

--- solution ---

1. $1{,}03^5 \approx 1{,}1593$.
2. $1{,}1593 \times 0{,}86 \approx 0{,}997$ : une perte de $0{,}3$ %.
3. Cinq bonnes années effacées par une seule.
:::

:::point id=P4 type=nombre reponse="-21.6" unite="k€"
Exemple fictif. Un fonds emprunte $1$ million d'euros à $3{,}5$ %, les change à $1{,}15$ et place les dollars à $5{,}75$ %, sans couverture. Un an plus tard, l'euro vaut $1{,}20$ dollar. Quel est son résultat, en milliers d'euros, au dixième, avec son signe ?
:::

## Le prix du même panier {#S4}

:::definition id=def-ppa titre="La parité des pouvoirs d'achat"
Le cours de change qui rendrait un même panier **aussi cher** dans les deux pays. Si le marché cote l'euro plus bas, on le dit **sous-évalué** ; plus haut, **surévalué**.
:::

Un panier à $600$ dollars là-bas et $500$ € ici donne une parité de $600/500 = 1{,}20$. Rien n'oblige le marché à y revenir demain.

:::propriete id=prop-ppa-relative titre="La version relative"
Si le panier américain monte de $\pi_{\text{USD}}$ et le panier européen de $\pi_{\text{EUR}}$, la parité est multipliée par $\frac{1+\pi_{\text{USD}}}{1+\pi_{\text{EUR}}}$.
:::

:::demonstration de=prop-ppa-relative
**Idée.** La parité est un quotient de deux paniers. On suit chaque panier.

1. Au départ, la parité vaut $\frac{A}{B}$, avec $A$ le panier en dollars et $B$ le panier en euros.
2. Un an après, les paniers coûtent $A\,(1+\pi_{\text{USD}})$ et $B\,(1+\pi_{\text{EUR}})$.
3. Leur quotient est $\frac{A}{B} \times \frac{1+\pi_{\text{USD}}}{1+\pi_{\text{EUR}}}$.
:::

La monnaie du pays où les prix montent le plus vite tend à baisser, sur de longues années. La formule est celle du terme, où l'inflation a pris la place des taux.

:::finance faits="eurusd_fin_2024,eurusd_fin_2025,eurusd_var_2025_pct"
Fin 2024, un euro valait 1,0406 dollar. Fin 2025, il en valait 1,1747 : une hausse de 12,89 % en un an. Pour que les étiquettes l'expliquent, il aurait fallu que les prix américains montent d'environ 13 % de plus que les prix européens. À un an, une monnaie suit bien d'autres forces que les prix : les taux, les peurs, les placements.
:::

Une autre raison tient au panier lui-même. Un kilo de cuivre voyage ; une coupe de cheveux, non. Les prix de ce qui ne voyage pas n'ont aucun marchand pour les rapprocher.

:::point id=P5 type=nombre reponse="1.2475"
Exemple fictif. La parité des pouvoirs d'achat est de $1{,}20$ dollar pour un euro. En un an, les prix montent de $5$ % aux États-Unis et de $1$ % en Europe. Quelle est la nouvelle parité ? Quatre décimales.
:::

## Les comptes d'un pays avec le monde {#S5}

:::definition id=def-balance titre="La balance des paiements"
Elle note tout ce qui passe la frontière en un an. Le **compte courant** : biens, services, revenus du travail et du capital, dons et transferts. Le **compte de capital**, souvent petit : par exemple une dette effacée. Le **compte financier** : les prêts et les actifs qui changent de mains, réserves de la banque centrale comprises.
:::

Les deux premières lignes, biens et services, donnent les **exportations nettes** que l'on compte dans le PIB. Le compte courant y ajoute les revenus et les transferts.

Un pays qui dépense plus qu'il ne gagne avec le monde doit financer la différence. Compte courant plus compte de capital : s'il manque de l'argent, le reste du monde l'apporte par le compte financier, en prêtant ou en achetant des actifs. Les statisticiens ajoutent une ligne d'**erreurs et omissions**, parce que tout ne se voit pas.

:::exemple titre="Tarsille fait ses comptes"
Pays fictif, en Md€. Biens vendus $150$, achetés $172$ ; services $+13$ ; revenus $-3$ ; dons et transferts $-2$ ; compte de capital $+1$ ; erreurs et omissions nulles. Combien le reste du monde apporte-t-il ?

--- solution ---

1. Biens : $150 - 172 = -22$.
2. Compte courant : $-22 + 13 - 3 - 2 = -14$.
3. Avec le compte de capital : $-13$. Le reste du monde apporte $13$ Md€.
:::

:::attention
Le signe du compte financier change selon les présentations : $+13$ si l'on compte l'argent qui entre, $-13$ si l'on compte les avoirs du pays moins ses dettes nouvelles. Lis la convention avant le nombre. Et un déficit courant n'est pas une perte : tout dépend de ce que l'on a acheté avec.
:::

:::point id=P6 type=nombre reponse="8" unite="Md€"
Pays fictif, en Md€ : biens vendus $210$, biens achetés $185$, services $-14$, revenus du travail et du capital $+6$, dons et transferts $-9$. Quel est le solde du compte courant ?
:::

:::definition id=def-regimes titre="Les régimes de change"
**Flottant** : le marché fait le cours. **Fixe**, ou ancré : la banque centrale promet un cours et le défend, avec ses réserves et ses taux. **Commun** : plusieurs pays partagent une seule monnaie et une seule banque centrale.
:::

Un pays ne peut pas avoir à la fois un cours fixe, des capitaux qui circulent librement et des taux bien à lui. Si Tarsille promet $8$ tarsins pour un euro et baisse ses taux sous ceux de l'euro, l'argent part chercher mieux. Elle rachète alors sa monnaie avec ses réserves, jusqu'au jour où elle remonte ses taux ou lâche sa promesse. « Fixe » veut dire défendu, pas garanti.

## Comme en entretien {#S6}

:::exemple titre="Trois taux et une question"
Exemple fictif. $S = 1{,}22$ ; à un an, $3$ % en euros et $1$ % en dollars. Donner le terme, puis le commenter.

--- solution ---

1. **Comment y penser.** L'euro rapporte plus, il doit valoir moins à terme : j'attends un nombre sous $1{,}22$. $1{,}22 \times \frac{1{,}01}{1{,}03} \approx 1{,}1963$.
2. **À voix haute.** « Environ $1{,}1963$. Le terme ne dit pas où va l'euro : il rend équivalents un placement en euros et un placement en dollars couvert. »
:::

:::exemple titre="Couvrir, ou attendre ?"
Exemple fictif. Une société européenne recevra $500\,000$ dollars dans un an. Le terme est à $1{,}25$. Son directeur veut attendre « parce que le dollar va monter ».

--- solution ---

1. **Comment y penser.** À terme, elle touche $400\,000$ €, quoi qu'il arrive. À $1{,}35$, elle en toucherait environ $370\,400$ ; à $1{,}15$, environ $434\,800$. La question n'est pas « où va le dollar ? », c'est « que se passe-t-il si vous avez tort ? ».
2. **À voix haute.** « Si une perte de trente mille euros met une paie en danger, je couvre. Sinon, c'est un pari, et je le présente comme tel. »
:::

:::resume
- Un cours s'écrit avec ses unités : combien de quoi, pour un quoi. On barre celle qui gêne.
- Parité couverte : $F = S\,\frac{1+i_{\text{USD}}}{1+i_{\text{EUR}}}$. La monnaie comptée va en haut. Celle qui rapporte le plus vaut moins à terme.
- Terme coté trop bas : on achète l'euro à terme. Trop haut : on le vend.
- Parité non couverte : la même égalité, en moyenne et sans garantie. Le portage gagne souvent peu, et perd parfois beaucoup.
- Pouvoirs d'achat : le cours qui égalise deux paniers. Une pente de très long terme.
- Balance des paiements : ce qui manque au compte courant et au compte de capital vient du reste du monde.
- Change fixe, capitaux libres, taux à soi : deux sur trois.
:::

:::references
- [cfa-programme] couvre : les taux de change, les parités et la balance des paiements, dans le thème Economics du niveau I ; vue d'ensemble, en anglais.
- [bkm-investments] couvre : la parité des taux d'intérêt et le risque de change d'un placement à l'étranger, en anglais.
:::
