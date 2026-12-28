## « Tell me about yourself » {#S1}

:::presentation
Un entretien d'entraînement, filmé, puis remonté prise par prise. Elspeth dirige une équipe qui prête à des lieux de loisirs ; Tomasz et Adaeze ont étudié la même société cotée, Steamholt, qui exploite des saunas urbains (exemple fictif). Leurs réponses vagues ne sont pas fausses : elles ne laissent rien à noter. Tu apprends à les réparer, puis à les dire en anglais : ta présentation, un DCF, les trois états, *Why this desk?*, et un calcul que l'on t'entend faire.
:::

:::objectifs
- Te présenter en anglais en quatre-vingt-dix secondes et finir par le poste.
- Raconter un DCF en cinq phrases, conclure par un prix, et tenir la relance.
- Suivre un paiement d'avance dans les trois états, à voix haute, avec un contrôle.
- Répondre à *Why this desk?* avec un fait, un geste et une question.
- Résoudre un petit problème à voix haute, de l'hypothèse au contrôle.
:::

:::definition id=def-presentation titre="Une présentation qui mène au poste"
Quatre temps, une phrase ou deux chacun : **ce que je sais faire**, **une preuve** avec un nombre, **ce que j'en ai tiré**, **pourquoi ici**. À $110$ mots par minute, un repère d'exercice et non une norme, quatre-vingt-dix secondes font $165$ mots.
:::

Une vie racontée dans l'ordre du calendrier garde le poste pour la fin, là où l'on coupe. S'il faut raccourcir, retire la phrase qui ne mène à rien dans le métier, même si c'est la plus jolie.

:::exemple titre="La présentation d'Adaeze"
« Tell me about yourself. » Que dit-elle, en quatre phrases ?

--- solution ---

1. **Ce qu'elle sait faire.** « I analyse small leisure companies, from their accounts to their cash. »
2. **La preuve.** « Last spring, I found a £40,000 gap in a climbing gym's cash forecast. » (*gap* : un trou ; *cash forecast* : prévision de trésorerie ; *climbing gym* : salle d'escalade.)
3. **Ce qu'elle en a tiré.** « That gap taught me to check the cash before I believe the profit. »
4. **Pourquoi ici.** « Your team lends to gyms, pools and saunas: I want to do this work here. » (*lend* : prêter.)
:::

:::point id=P1 type=nombre reponse="78" unite="secondes"
Ton brouillon compte 143 mots. Tu parles à 110 mots par minute. Combien de secondes dure-t-il ?
:::

## « Walk me through your DCF » {#S2}

:::definition id=def-dcf titre="DCF, actualiser, valeur terminale"
Un **DCF** (*discounted cash flow*) ramène les flux de trésorerie futurs à leur valeur d'aujourd'hui, puis les additionne. **Actualiser** (*discount*), c'est diviser par $1$ plus le taux, une fois par année d'attente. La **valeur terminale** (*terminal value*) résume en un montant toutes les années qui suivent la prévision. Le tout donne la **valeur d'entreprise** (*enterprise value*) : on retire la dette nette pour obtenir la part des actionnaires.
:::

Tu approfondiras plus tard le choix du taux et des flux. Ici, le raccourci suffit : pour un flux qui croît sans fin à un rythme $g$ plus petit que le taux $k$, valeur $= \dfrac{\text{flux de l'an prochain}}{k - g}$.

:::exemple titre="Steamholt en cinq phrases"
Flux de l'an prochain : $10$ M£, puis $2$ % de plus par an. Coût du capital : $10$ %. Dette nette : $35$ M£. Dix millions d'actions, à $12$ livres. « Walk me through it. »

--- solution ---

1. « I forecast free cash flow for the next two years. » $10$, puis $10{,}2$ M£.
2. « I add a terminal value for everything after that. » $10{,}404 / 0{,}08 = 130{,}05$ M£, vus de la fin de l'année $2$.
3. « I discount it all back to today at 10%. » $10 / 1{,}1 + 10{,}2 / 1{,}21 + 130{,}05 / 1{,}21 = 125$ M£.
4. « I subtract net debt to get the value of the equity. » $125 - 35 = 90$ M£.
5. « I divide by the number of shares: £9 a share, against a price of £12. » $90 / 10 = 9$.
:::

:::attention
Sans la dette nette, le calcul donne $12{,}50$ livres, tout près du prix. Un résultat faux peut tomber juste à côté du bon : contrôle les étapes, pas la ressemblance.
:::

:::propriete id=prop-croissance-supposee titre="La croissance que suppose un prix"
À partir du prix, on retrouve la valeur d'entreprise : prix × nombre d'actions + dette nette. Puis **croissance supposée = taux − flux de l'an prochain ÷ valeur d'entreprise**. C'est la formule précédente, retournée : si valeur = flux ÷ (taux − croissance), alors taux − croissance = flux ÷ valeur. Le nombre se lit à taux et flux donnés : avec un taux plus bas, le même prix suppose moins de croissance.
:::

Un contrôle de métier : aucune société ne grandit sans fin plus vite que l'économie entière, elle finirait par la dépasser. Une croissance supposée très haute est donc un argument à elle seule.

Pourquoi la somme de flux sans fin est-elle finie ? Vu d'aujourd'hui, chaque flux vaut le précédent multiplié par $\frac{1{,}02}{1{,}10} \approx 0{,}927$ : une suite géométrique de raison comprise entre $0$ et $1$. Dans ce modèle à deux années, la valeur terminale fait $107{,}5 / 125 = 86$ % du total. Avec dix années détaillées, elle en ferait $47$ %, pour la même valeur : la part dépend du découpage, la valeur dépend de l'hypothèse de croissance.

:::point id=P3 type=nombre reponse="4.5" unite="livres"
Une société (exemple fictif) aura $4$ M£ de flux dans un an, puis $4$ % de plus chaque année. Coût du capital : $9$ %. Dette nette : $26$ M£. Il y a $12$ millions d'actions. Que vaut une action selon ce calcul, en livres ?
:::

## « How do the three statements link? » {#S3}

:::definition id=def-paiement-avance titre="Un paiement d'avance dans les trois états"
Au **compte de résultat** (*income statement*) : seulement les mois servis, moins l'impôt. Au **tableau des flux** (*cash flow statement*) : tout l'argent reçu. Au **bilan** (*balance sheet*) : la trésorerie à l'actif ; en face, les **produits constatés d'avance** (*deferred income*), soit les mois qui restent à servir, l'impôt à payer (*tax payable*) et le résultat, dans les capitaux propres (*equity*).
:::

:::exemple titre="Douze millions le 1er novembre"
Un client paie $12$ M£ pour douze mois d'accès. Clôture le 31 décembre ; impôt de $25$ %, payé plus tard ; pas d'autre coût.

--- solution ---

1. **Income statement.** Deux mois sur douze : $+2$ de ventes, $-0{,}5$ d'impôt, $+1{,}5$ de résultat net.
2. **Cash flow statement.** $+12$ de trésorerie.
3. **Balance sheet.** Actif : $+12$. En face : $+10$ de *deferred income*, $+0{,}5$ de *tax payable*, $+1{,}5$ d'*equity*.
4. **Contrôle.** $10 + 0{,}5 + 1{,}5 = 12$.
5. **L'année suivante.** Dix mois servis : $10 - 2{,}5 = 7{,}5$ M£ de résultat net, et plus rien à encaisser de ce client.
:::

:::point id=P2 type=nombre reponse="18" unite="M£"
Un client paie $30$ M£ le 1er septembre pour dix mois d'accès (exemple fictif). L'impôt est de $25$ %. Quel montant figure en *deferred income* au 31 décembre, en M£ ?
:::

## « Why this desk? » {#S4}

:::definition id=def-pourquoi titre="Fait, geste, question"
Une réponse à *Why this desk?* (*desk* : ici, une équipe de la banque) tient en trois morceaux. **Un fait** sur l'équipe, que l'on peut vérifier. **Un geste** que tu as déjà fait et qui ressemble au leur. **Une question** précise, qui n'irait pas à une autre équipe.
:::

:::exemple titre="Vingt secondes pour une équipe qui visite"
L'équipe d'Elspeth visite chaque site avant de prêter. Que dit Adaeze ?

--- solution ---

1. **Le fait.** « You visit every site before you lend. »
2. **Le geste.** « I did the same at two gyms: I counted the customers to test the sales figures. »
3. **La question.** « What do you look at when a site is empty on the day? » (*on the day* : le jour de la visite.)
:::

:::finance sans_donnees="exemple fictif : le rapport d'une équipe de prêt"
Un rapport annonce $14$ prêts pour $70$ M£. Tous les candidats l'ont lu ; peu ont divisé : $70 / 14 = 5$ M£ par prêt. « Your average loan is about £5m. Is that a choice or a limit? » Le nombre est à toi, et il ouvre une conversation.
:::

Un fait que tu n'as pas pu vérifier ne s'affirme pas : il se pose en question.

:::point id=P4 type=ensemble forme=numeros reponse="{1 ; 5}"
« Why this desk? » Cinq phrases de candidats, pour une équipe qui prête sur sept ans au plus (exemple fictif). Lesquelles ne contiennent ni fait sur l'équipe, ni geste déjà fait, ni question ? Écris leurs numéros.

1. « I have always admired your values. »
2. « You never lend for more than seven years. »
3. « I counted the customers of two gyms to test their sales figures. »
4. « Why seven years and not ten? »
5. « I am ready to give my very best. »
:::

## Penser tout haut {#S5}

:::definition id=def-tout-haut titre="Restate, assume, compute, check"
***Restate*** : redire la question avec tes mots. ***Assume*** : dire ce que tu supposes. ***Compute*** : calculer par étapes, à voix haute. ***Check*** : contrôler par un autre chemin. Celui qui écoute suit chaque étape, et peut te poser la question qui te remet sur la route.
:::

:::exemple titre="« When does B catch up? »"
« Company A has 120 shops and opens 2 a month. Company B has 36 and opens 8. When does B catch up? » (*catch up* : rattraper.)

--- solution ---

1. **Restate.** « So I need the month when both have the same number of shops. »
2. **Assume.** « I'll assume no shops close. »
3. **Compute.** « The gap is 84 shops, and it shrinks by 6 a month: 14 months. » (*shrink* : rétrécir.) $120 - 36 = 84$ et $8 - 2 = 6$.
4. **Check.** « 120 plus 28, 36 plus 112: both 148. »
:::

:::attention
C'est l'**écart** que l'on comble. Si les deux grandissent, leurs vitesses se retranchent ; si l'une monte et l'autre descend, elles s'ajoutent ; si les vitesses sont égales, l'écart ne bouge pas.
:::

:::point id=P5 type=nombre reponse="12" unite="mois"
Une chaîne A compte 90 cafés et en ouvre 3 par mois. Sa rivale B en compte 30 et en ouvre 8. Au bout de combien de mois B rattrape-t-elle A ?
:::

## Comme en entretien {#S6}

Chaque question se traite en trois temps : comment y penser, le calcul, et deux phrases à dire.

:::exemple titre="« At £12, what growth is the market assuming? »"
Steamholt : flux de $10$ M£ dans un an, coût du capital de $10$ %, dette nette de $35$ M£, dix millions d'actions.

--- solution ---

1. **Comment y penser.** On remonte le calcul : du prix à la valeur d'entreprise, puis à la croissance.
2. **Le calcul.** $12 \times 10 + 35 = 155$ M£. $10 / 155 \approx 6{,}452$ %. $10 - 6{,}452 = 3{,}548$, soit environ $3{,}5$ % par an.
3. **À voix haute.** « At £12, the market is pricing in about 3.5% growth forever. My model assumes 2%, so the real question is which of the two this business can sustain. »
:::

Une hypothèse fragile ne se nie pas, elle se teste : entre $1$ % et $3$ % de croissance, la valeur va de $7{,}61$ à $10{,}79$ livres. Si l'on te demande ce que tu ignores, dis-le en une phrase et donne la première chose que tu vérifierais : « I don't know their debt terms. I'd start with the loan agreement. » (*debt terms* : conditions de la dette ; *loan agreement* : contrat de prêt.)

:::resume
- Présentation : ce que je sais faire, une preuve, ce que j'en ai tiré, pourquoi ici. On coupe ce qui ne mène à rien, pas la fin.
- DCF : prévoir, résumer la suite, actualiser, retirer la dette nette, partager. Le dernier mot est un prix.
- Croissance supposée = taux − flux ÷ valeur d'entreprise au prix du marché.
- Paiement d'avance : le résultat suit les mois servis, la trésorerie suit le virement. Les deux côtés du bilan montent d'autant.
- *Why this desk?* : un fait, un geste, une question. Un fait non vérifié devient une question.
- Tout haut : *restate, assume, compute, check*. C'est l'écart que l'on comble.
:::

:::references
- [openstax-finance] couvre : la valeur actuelle, l'actualisation et les trois états, en anglais ; manuel gratuit.
- [mit-15-401] couvre : l'actualisation et l'évaluation d'une action par ses flux futurs ; cours filmé, en anglais.
- [mi-ib-questions] couvre : des familles de questions d'entretien sur les comptes et la valorisation, en anglais ; site qui vend des formations.
:::
