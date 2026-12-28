## Une offre sur la table {#S1}

:::presentation
Une chanteuse touche $1{,}2$ M€ de droits par an, un peu moins chaque année. On lui propose $9{,}5$ M€ pour tout racheter. Elle a en tête $18{,}8$ M€. Son voisin a vendu huit fois ses droits. Quel est le bon nombre ? Ce chapitre donne quatre outils pour répondre : savoir d'où vient un nombre, additionner des flux qui changent de taille, mesurer ce que pèse le futur lointain, et compter en choses plutôt qu'en euros.
:::

:::objectifs
- Dire d'où vient un nombre : valeur intrinsèque, valeur relative, valeur de transaction ou prix coté.
- Calculer la valeur de flux qui baissent ou qui montent, sur une durée finie ou sans fin.
- Dire quelle part de la valeur vient après une année donnée.
- Corriger une valeur quand l'argent arrive en milieu d'année.
- Passer d'un taux nominal à un taux réel, et donner à chaque flux le taux qui parle sa langue.
:::

Tous les noms et montants sont fictifs, sauf mention contraire. Les impôts sont ignorés. Sauf indication, les flux tombent en fin d'année et le premier arrive dans un an. $k$ est le taux exigé, $g$ la croissance annuelle des flux.

:::definition id=def-valeurs titre="Trois valeurs et un prix"
- **Valeur intrinsèque** : des flux futurs, ramenés à aujourd'hui avec un taux. Elle dépend de la personne qui choisit ce taux.
- **Valeur relative** : le prix payé pour des biens semblables, appliqué au tien. Elle suppose que le tien leur ressemble.
- **Valeur de transaction** : ce qu'un acheteur précis accepte de payer, avec ses projets à lui.
- **Prix coté** : le dernier prix échangé en bourse.
:::

Le bilan donne un cinquième nombre, la **valeur comptable** : ce qui a été payé, moins l'usure. Astrévane fabrique des viseurs d'étoiles pour satellites. Ses capitaux propres font $12$ € par action et son action se négocie $30$ €. Le bilan ne contient ni les commandes à venir ni le savoir-faire ; la bourse, elle, paie ce qu'elle attend.

Une valorisation est une suite d'hypothèses, sourcées ou annoncées. Deux personnes honnêtes peuvent donc trouver deux nombres.

:::exemple titre="Un papier, deux valeurs"
Exemple fictif. Un papier paie $1\,100$ € dans un an. Tu exiges $10$ %, un acheteur $4$ %. Il t'offre $1\,030$ €. Qui y perd ?

--- solution ---

1. Pour toi : $\dfrac{1\,100}{1{,}10} = 1\,000$ €. Tu gagnes $30$ €.
2. Pour lui : $\dfrac{1\,100}{1{,}04} \approx 1\,058$ €. Il gagne $28$ €.
3. Personne n'y perd. Un prix situé entre deux valeurs arrange les deux.
:::

:::point id=P1 type=nombre reponse="171000" unite="€"
Exemple fictif. Dans ta rue, les places de parking se vendent dix-huit fois leur loyer annuel. La tienne rapporte $9\,500$ € par an. Combien vaudrait-elle au même tarif, en € ?
:::

## De l'argent qui fond ou qui grandit {#S2}

D'une année à la suivante, un flux est multiplié par $1 + g$, et il attend un an de plus : on le divise par $1 + k$. Vu d'aujourd'hui, le facteur de passage est $q = \dfrac{1 + g}{1 + k}$. Rien n'interdit à $g$ d'être négatif.

:::propriete id=prop-rente titre="Une rente qui change de taille"
$n$ flux annuels, le premier égal à $F_1$ dans un an, chacun égal au précédent multiplié par $1 + g$. Si $g \neq k$, leur valeur aujourd'hui est

$$V = \dfrac{F_1}{k - g}\left(1 - q^n\right), \qquad q = \dfrac{1 + g}{1 + k}$$

Si $g = k$, elle vaut $V = \dfrac{n F_1}{1 + k}$.
:::

:::demonstration de=prop-rente
**Idée.** Ramener chaque flux à aujourd'hui, et reconnaître une suite géométrique.

1. Le premier flux vaut aujourd'hui $\dfrac{F_1}{1 + k}$. Chaque flux suivant vaut le précédent multiplié par $q$.
2. Donc $V = \dfrac{F_1}{1 + k}\left(1 + q + q^2 + \dots + q^{n-1}\right)$.
3. Si $q = 1$, c'est-à-dire $g = k$, la parenthèse contient $n$ fois le nombre $1$ : $V = \dfrac{n F_1}{1 + k}$.
4. Sinon, la parenthèse vaut $\dfrac{1 - q^n}{1 - q}$, donc $V = \dfrac{F_1\,(1 - q^n)}{(1 + k)(1 - q)}$.
5. Or $(1 + k)(1 - q) = (1 + k) - (1 + g) = k - g$. On remplace, et la formule est là.
:::

La formule donne la valeur **un an avant le premier flux**. Si ce premier flux arrive dans trois ans, elle donne une valeur dans deux ans : il reste à la diviser par $(1 + k)^2$.

:::exemple titre="Le catalogue de Mado"
Exemple fictif. $1{,}2$ M€ dans un an, puis $-5$ % par an, $30$ versements, taux exigé $10$ %. Combien valent ces droits aujourd'hui ?

--- solution ---

1. $k - g = 0{,}10 + 0{,}05 = 0{,}15$, donc $\dfrac{1{,}2}{0{,}15} = 8$ M€ si les versements ne s'arrêtaient jamais.
2. $q^{30} = \left(\dfrac{0{,}95}{1{,}10}\right)^{30} \approx 0{,}012$.
3. $V \approx 8 \times (1 - 0{,}012) \approx 7{,}9$ M€, soit $6{,}6$ fois les droits de l'an prochain.
4. Un voisin dont les droits baissent de $2$ % seulement obtient $8{,}1$ fois les siens. « Huit fois » était le bon tarif, pour un autre catalogue.
:::

:::attention
La formule demande une règle : chaque flux égal au précédent multiplié par un même nombre. Pour $0{,}8$ puis $2$ puis $0{,}6$ M€, il n'y en a pas. On ramène alors les flux un par un : à $10$ %, environ $2{,}83$ M€.
:::

:::point id=P2 type=nombre reponse="11.1" unite="M€" tolerance="0.05"
Exemple fictif. Une carrière de marbre rapporte $3$ M€ dans un an, puis $10$ % de moins chaque année, six versements en tout. On exige $8$ %. Combien vaut-elle aujourd'hui, en M€, au dixième ?
:::

:::definition id=def-milieu titre="La convention de milieu d'année"
Quand l'argent arrive tout au long de l'année, on fait comme s'il tombait au milieu. Chaque flux avance de six mois, donc la valeur calculée en fin d'année est multipliée par $(1 + k)^{0{,}5} = \sqrt{1 + k}$.
:::

Pour Mado : $7{,}9 \times \sqrt{1{,}10} \approx 8{,}3$ M€. Ce n'est pas la moitié du taux : $1{,}05 \times 1{,}05 = 1{,}1025$, alors que deux demi-années doivent refaire exactement $1{,}10$.

:::point id=P3 type=nombre reponse="66.82" unite="M€" tolerance="0.02"
Exemple fictif. Une valeur calculée en fin d'année, à $9$ %, est de $64$ M€. L'argent arrive en fait en milieu d'année. Quelle est la valeur corrigée, en M€, avec deux décimales ?
:::

## Et si cela ne s'arrête jamais ? {#S3}

:::propriete id=prop-sans-fin titre="Quand l'horizon s'éloigne"
Si $-1 < g < k$, la valeur sur $n$ années se rapproche, quand $n$ grandit, de

$$V = \dfrac{F_1}{k - g}$$

La part de cette valeur qui vient **après** la $n$-ième année est $q^n$.
:::

:::demonstration de=prop-sans-fin
**Idée.** Regarder ce que devient $q^n$.

1. Si $-1 < g < k$, alors $0 < 1 + g < 1 + k$, donc $0 < q < 1$.
2. Un nombre entre $0$ et $1$, multiplié encore et encore par lui-même, se rapproche de $0$ autant qu'on veut. Par exemple $0{,}944^{10} \approx 0{,}56$, $0{,}944^{40} \approx 0{,}10$, $0{,}944^{100} \approx 0{,}003$. La preuve complète appartient à l'étude des limites.
3. Donc $1 - q^n$ se rapproche de $1$, et $V$ de $\dfrac{F_1}{k - g}$.
4. Ce qui manque après $n$ années est $\dfrac{F_1}{k - g} \times q^n$ : c'est la fraction $q^n$ du total.
:::

:::exemple titre="Un groupe de rock, quatre durées"
Exemple fictif. $6$ M€ dans un an, puis $+2$ % par an, taux exigé $8$ %. Que vaut le catalogue sur $10$, $20$, $40$ ans, et sans fin ?

--- solution ---

1. Sans fin : $\dfrac{6}{0{,}06} = 100$ M€.
2. $q = \dfrac{1{,}02}{1{,}08}$, donc $q^{10} \approx 0{,}565$, $q^{20} \approx 0{,}319$, $q^{40} \approx 0{,}102$.
3. Les valeurs sont $43{,}5$, puis $68{,}1$, puis $89{,}8$ M€.
4. Toutes les années après la quarantième pèsent $10{,}2$ M€. Le lointain est immense, et il compte peu.
:::

Deux cas font trébucher.

- **$g = k$.** La formule divise par zéro, mais le contrat a une valeur. $5{,}4$ M€ dans un an, puis $+8$ % par an pendant dix versements, à $8$ % : chaque flux pèse $\dfrac{5{,}4}{1{,}08} = 5$ M€, donc $50$ M€ en tout.
- **$g > k$.** Sur une durée finie, on additionne sans difficulté. Sans fin, chaque flux pèserait plus que le précédent et la somme dépasserait tout nombre. C'est alors l'hypothèse de croissance qu'il faut revoir.

:::point id=P4 type=nombre reponse="15" unite="M€" tolerance="0.05"
Exemple fictif. Les droits d'un roman policier rapportent $2{,}1$ M€ dans un an, puis $4$ % de moins chaque année, sans fin. On exige $10$ %. Combien valent-ils aujourd'hui, en M€ ?
:::

## Des euros d'aujourd'hui {#S4}

:::definition id=def-fisher titre="Taux nominal et taux réel"
Le taux **nominal** dit combien d'euros tu gagnes. Le taux **réel** dit combien de choses en plus tu peux acheter. L'**inflation** est la hausse des prix. La relation de Fisher les relie :

$$1 + k_{\text{nominal}} = (1 + k_{\text{réel}})(1 + \text{inflation})$$
:::

Pourquoi diviser ? Avec $100$ € et un panier à $100$ €, tu as un panier. Après un an à $7{,}1$ %, tu as $107{,}10$ €. Si les prix ont monté de $2$ %, le panier coûte $102$ €. Tu achètes $\dfrac{107{,}10}{102} = 1{,}05$ panier : $5$ % réels, et non $5{,}1$.

:::finance faits="inflation_france_2022_pct"
En 2022, les prix à la consommation ont augmenté de 5,2 % en France, en moyenne sur l'année. Une paie augmentée de 3 % cette année-là achetait donc environ 2,1 % de choses en moins, pour qui achète le panier moyen : $\dfrac{1{,}03}{1{,}052} \approx 0{,}979$. L'exemple de la paie est fictif ; la hausse des prix vient de l'Insee.
:::

:::exemple titre="Un pays où la monnaie s'affole"
Exemple fictif. Un livret paie $40$ % et les prix montent de $25$ %. Quel est le taux réel ?

--- solution ---

1. $\dfrac{1{,}40}{1{,}25} = 1{,}12$ : $12$ % réels.
2. La soustraction annonçait $15$ %. L'écart, $3$ points, est le produit du taux réel par l'inflation : $0{,}12 \times 0{,}25 = 0{,}03$.
3. Avec de petits taux, ce produit est minuscule, et retrancher donne presque le bon nombre.
:::

:::point id=P5 type=nombre reponse="9.18" unite="%" tolerance="0.01"
Exemple fictif. Tu veux gagner $3$ % réels par an, et les prix montent de $6$ % par an. Quel taux nominal faut-il exiger, en %, avec deux décimales ?
:::

:::propriete id=regle-coherence titre="À chaque flux son taux"
- Flux réel, écrit en euros d'aujourd'hui : taux réel.
- Flux nominal, écrit en euros de l'année du paiement : taux nominal.
- Flux après impôt : taux après impôt.
- Flux destiné à tous ceux qui financent l'entreprise : leur taux à tous. Flux destiné aux actionnaires : le taux des actionnaires.
:::

:::demonstration de=regle-coherence
**Idée.** Pour les deux premières lignes, montrer que les deux chemins donnent le même nombre.

1. Un flux réel $F$ reçu dans $t$ ans vaut $F \times (1 + \text{inflation})^t$ en euros de ce jour-là.
2. On le ramène à aujourd'hui avec le taux nominal : $\dfrac{F \times (1 + \text{inflation})^t}{(1 + k_{\text{nominal}})^t}$.
3. Par la relation de Fisher, cette fraction vaut $\dfrac{F}{(1 + k_{\text{réel}})^t}$ : c'est exactement le chemin réel.
4. Si on ne traduit que l'un des deux, l'égalité tombe. Les autres lignes suivent la même logique : un taux rémunère quelqu'un, il faut lui comparer l'argent que cette personne reçoit.
:::

:::exemple titre="Deux cents, ou cent quarante et un ?"
Exemple fictif. Un contrat paie $10$ M€ par an en euros d'aujourd'hui, sans fin. Inflation $2$ %, taux réel $5$ %, taux nominal $7{,}1$ %. Combien vaut-il ?

--- solution ---

1. En réel : $\dfrac{10}{0{,}05} = 200$ M€.
2. En nominal : le premier versement est $10{,}2$ M€ et il grandit de $2$ % par an. $\dfrac{10{,}2}{0{,}071 - 0{,}02} = \dfrac{10{,}2}{0{,}051} = 200$ M€.
3. Le mélange $\dfrac{10}{0{,}071} \approx 141$ M€ répond à une autre question : la valeur de $10$ M€ figés, que la hausse des prix grignote.
:::

:::point id=P6 type=nombre reponse="125" unite="M€" tolerance="0.5"
Exemple fictif. Un entrepôt rapporte $5$ M€ de loyers par an en euros d'aujourd'hui, sans fin : ils suivent les prix. Le taux exigé est de $6{,}08$ % nominal, soit $4$ % réel. Combien vaut-il, en M€ ?
:::

## Comme en entretien {#S5}

Trois questions avant tout calcul. Quand arrive l'argent ? En quelle langue est-il compté ? Au taux de qui ?

:::exemple titre="La part du lointain"
Exemple fictif. $100$ k€ l'an prochain, $+2$ % par an sans fin, à $7$ %. Combien, et quelle part après la vingtième année ?

--- solution ---

1. **Comment y penser.** $\dfrac{100}{0{,}05} = 2\,000$ k€. La part lointaine est $\left(\dfrac{1{,}02}{1{,}07}\right)^{20} \approx 0{,}384$.
2. **À voix haute.** « Deux millions, dont plus du tiers repose sur ce qui se passera après la vingtième année. Je présenterais donc le deux pour cent avant le résultat. »
:::

:::exemple titre="Plus vite que le taux"
Exemple fictif. $4$ M€ dans un an, $+10$ % par an, dix versements, à $5$ %. Peut-on calculer ?

--- solution ---

1. **Comment y penser.** Dix flux, donc une somme ordinaire : $\dfrac{4}{-0{,}05}\left(1 - \left(\dfrac{1{,}10}{1{,}05}\right)^{10}\right) \approx 47{,}4$ M€.
2. **À voix haute.** « Quarante-sept millions sur dix ans. Sans fin, la somme n'existe plus, et c'est l'hypothèse qu'il faut changer. »
:::

:::exemple titre="Mado signe-t-elle ?"
Exemple fictif. Les droits valent $7{,}9$ M€ au taux de Mado, $10$ %. Le fonds Ritournelle exige $7$ % et offre $9{,}5$ M€. Qui se trompe ?

--- solution ---

1. **Comment y penser.** Au taux du fonds : $\dfrac{1{,}2}{0{,}12}\left(1 - \left(\dfrac{0{,}95}{1{,}07}\right)^{30}\right) \approx 9{,}7$ M€.
2. Le prix est au-dessus de la valeur de Mado et en dessous de celle du fonds.
3. **À voix haute.** « Mêmes flux, deux taux, deux valeurs, et un prix qui s'est glissé entre les deux. Personne ne se trompe. »
:::

:::resume
- D'où vient ce nombre ? Des flux et un taux, des biens semblables, un acheteur précis, ou une séance de bourse.
- $V = \dfrac{F_1}{k - g}\left(1 - q^n\right)$ avec $q = \dfrac{1 + g}{1 + k}$, valeur prise un an avant le premier flux. $g$ peut être négatif.
- $g = k$ : $V = \dfrac{n F_1}{1 + k}$. $g > k$ : permis sur une durée finie seulement.
- Sans fin, si $-1 < g < k$ : $\dfrac{F_1}{k - g}$. La part après $n$ années est $q^n$.
- Milieu d'année : multiplier par $\sqrt{1 + k}$.
- Fisher : on divise, on ne retranche pas. Flux réel, taux réel ; flux nominal, taux nominal.
- Erreurs fréquentes : additionner des euros de dates différentes, oublier la date où la formule place la valeur, donner un taux nominal à un flux réel.
:::

:::references
- [vernimmen] couvre : valeur, prix, actualisation et cohérence entre flux et taux.
- [mit-15-401] couvre : les rentes croissantes et l'inflation, cours gratuit en anglais.
- [insee-prix-consommation-2023] couvre : la hausse des prix à la consommation en France.
:::
