## Seize lignes, quatre questions {#S1}

:::presentation
Un groupe te demande de l'argent. Son bilan tient sur une page et compte une bonne quinzaine de lignes, sans un mot d'explication. Un prêteur n'en lit pas quinze : il pose quatre questions et sait où regarder. Ce chapitre t'apprend à regrouper les lignes, à dire ce que vaut un achat payé trop cher, et à calculer la dette d'un groupe **avec** les loyers qu'il a promis de payer. C'est ce dernier nombre qui décide du prêt.
:::

:::objectifs
- Regrouper un bilan consolidé en quatre blocs, et en tirer le BFR.
- Calculer un écart d'acquisition, et dire ce que sa dépréciation change vraiment.
- Calculer une dette nette sans, puis avec les dettes de location.
- Calculer un ratio d'endettement et expliquer pourquoi il monte.
:::

Halverine (exemple fictif), un groupe qui fabrique des instruments de mesure, publie ce bilan au 31 décembre 2025, en millions d'euros (M€) : immobilisations $269$, stocks et créances $225$, trésorerie $16$ ; en face, capitaux propres $246$, emprunts $112$, dettes de location $50$, provisions $13$, dettes de l'activité $89$. Total : $510$ des deux côtés.

:::definition id=def-blocs titre="Quatre blocs"
- **Ce qui dure** : immobilisations, écart d'acquisition, droits d'utilisation, titres mis en équivalence.
- **Ce qui tourne** : stocks et créances, moins les dettes de l'activité.
- **Mis par les propriétaires** : les capitaux propres, minoritaires compris.
- **Prêté par des financeurs** : emprunts et dettes de location, moins la trésorerie.
:::

Le deuxième bloc est le **BFR**, l'argent que l'activité immobilise en permanence.

:::definition id=def-bfr titre="Le BFR d'un bilan consolidé"
Stocks, plus créances, moins dettes fournisseurs, moins dettes fiscales et sociales. Ni la trésorerie, ni les emprunts. Ici, les **provisions** restent à part.
:::

:::attention
Certains analystes rangent les provisions dans le BFR. Les deux usages existent. Ce qui compte : dire lequel on suit, et le garder d'une année à l'autre et d'une société à l'autre.
:::

:::exemple titre="Le BFR d'Halverine en 2024"
Exemple fictif, en M€ : stocks $84$, clients $97$, autres créances $11$, trésorerie $29$, fournisseurs $58$, dettes fiscales et sociales $26$. Quel est le BFR ?

--- solution ---

1. Ce que l'activité attend : $84 + 97 + 11 = 192$. La trésorerie n'en est pas.
2. Ce que l'activité doit : $58 + 26 = 84$.
3. BFR : $192 - 84 = 108$ M€.
:::

:::point id=P1 type=nombre reponse="58" unite="M€"
Exemple fictif, en M€. Bilan d'un groupe : machines $140$, stocks $47$, clients $63$, autres créances $8$, trésorerie $21$, emprunts $75$, provisions $6$, fournisseurs $39$, dettes fiscales et sociales $21$. Quel est son BFR, avec la règle de ce cours, en M€ ?
:::

## Payer plus que la valeur {#S2}

:::definition id=def-ecart titre="L'écart d'acquisition"
Les **actifs nets** d'une société sont ce qui resterait une fois ses dettes payées. L'**écart d'acquisition** est ce que l'acheteur a payé en plus de sa part de ces actifs nets. Il l'inscrit à son actif : il a acheté quelque chose que le bilan ne montre pas.
:::

Quoi ? Des équipes qui savent faire, des clients fidèles, des économies que l'on espère réaliser à deux. Les Anglais disent *goodwill*. Rien de tout cela ne se revend au détail.

:::exemple titre="Lentivoire, janvier 2024"
Halverine (exemple fictif) paie $60$ M€ pour $80$ % de Lentivoire, dont les actifs nets valent $50$ M€. Quel écart ? Que revient-il aux autres associés ?

--- solution ---

1. Part achetée : $0{,}8 \times 50 = 40$ M€.
2. Écart d'acquisition : $60 - 40 = 20$ M€.
3. Minoritaires : $0{,}2 \times 50 = 10$ M€. Ils n'ont rien vendu, et rien payé.
:::

Les normes internationales permettent aussi de compter l'écart des minoritaires. Cette seconde méthode donne un nombre plus grand des deux côtés du bilan. Les notes disent laquelle le groupe a choisie.

:::definition id=def-depreciation titre="Quand l'espoir baisse"
En normes internationales, l'écart d'acquisition ne s'**amortit** pas. Chaque année, le groupe vérifie qu'il vaut encore son prix. Sinon, il le **déprécie** : une perte dans le résultat, un actif plus petit. Il ne pourra pas revenir en arrière.
:::

:::attention
Déprécier ne fait sortir aucun argent. L'argent est sorti le jour de l'achat. La dépréciation avoue, plus tard, que l'on avait payé trop cher.
:::

:::point id=P2 type=nombre reponse="8" unite="M€"
Exemple fictif. Un groupe paie $48$ M€ pour $80$ % d'une société dont les actifs nets valent $45$ M€. Deux ans plus tard, il déprécie un tiers de l'écart d'acquisition. Quel écart reste-t-il à son actif, en M€ ?
:::

## Combien doit ce groupe ? {#S3}

:::definition id=def-location titre="Louer, c'est promettre"
Louer une boutique pour neuf ans, c'est promettre neuf ans de loyers. Depuis 2019, les normes internationales inscrivent cette promesse au bilan : une **dette de location** au passif, et un **droit d'utilisation** à l'actif, le droit de se servir du lieu.
:::

Cette règle vient d'une norme appelée IFRS 16. Les comptes français d'une société seule ne l'appliquent pas : le loyer y reste une charge ordinaire, et la promesse se lit dans les notes.

:::definition id=def-dette-nette titre="Dette nette, avec ou sans location"
Emprunts à plus d'un an, plus emprunts à moins d'un an, moins trésorerie : c'est la dette nette **sans** location. Ajoute les dettes de location : c'est la dette nette **avec** location. Les dettes fournisseurs n'y entrent jamais, elles sont déjà dans le BFR.
:::

:::propriete id=prop-emprunt titre="Emprunter ne change la dette nette que si l'on dépense"
Un groupe emprunte $x$ M€ et en dépense $d$. Sa dette nette augmente exactement de $d$.
:::

:::demonstration de=prop-emprunt
**Idée.** Suivre l'emprunt et la caisse séparément.

1. Avant, la dette nette vaut $E - T$, emprunts moins trésorerie.
2. Après l'emprunt, les emprunts valent $E + x$. La caisse a reçu $x$ et payé $d$ : elle vaut $T + x - d$.
3. Nouvelle dette nette : $(E + x) - (T + x - d) = E - T + d$. L'emprunt $x$ a disparu du calcul ; seule la dépense reste.
:::

Emprunter et garder l'argent en banque ne change donc rien. C'est pour cela qu'une dette nette peut même être négative : le groupe a plus d'argent que de dettes.

:::python
```python
emprunts = {2023: 70, 2024: 102, 2025: 112}
location = {2023: 44, 2024: 50, 2025: 50}
caisse = {2023: 25, 2024: 29, 2025: 16}
for an in emprunts:
    sans = emprunts[an] - caisse[an]
    print(an, sans, sans + location[an])
```

```sortie
2023 45 89
2024 73 123
2025 96 146
```
:::

:::point id=P3 type=nombre reponse="94" unite="M€"
Exemple fictif, en M€. Emprunts à plus d'un an $68$, emprunts à moins d'un an $17$, dettes de location $33$, dettes fournisseurs $41$, trésorerie $24$. Quelle est la dette nette, dettes de location comprises, en M€ ?
:::

## À qui sont les capitaux propres ? {#S4}

:::definition id=def-ratio titre="Le ratio d'endettement"
$$\text{ratio} = \frac{\text{dette nette}}{\text{capitaux propres}}$$
On prend les capitaux propres **totaux**, minoritaires compris : la dette nette est celle du groupe entier, filiales comprises. $50$ % veut dire : $50$ € prêtés pour $100$ € mis par les propriétaires.
:::

Les Anglais disent *gearing*. Il n'y a pas de seuil universel : une société d'autoroutes et un éditeur de logiciels ne se comparent pas.

:::exemple titre="Trois années d'Halverine"
Exemple fictif, en M€. Dette nette avec location : $89$, $123$, $146$. Capitaux propres totaux : $184$, $236$, $246$. Que devient le ratio ?

--- solution ---

1. $\dfrac{89}{184} \approx 48{,}4$ %, puis $\dfrac{123}{236} \approx 52{,}1$ %, puis $\dfrac{146}{246} \approx 59{,}3$ %.
2. Les capitaux propres montent eux aussi. Mais, sur deux ans, la dette a pris $64$ % et les capitaux propres $34$ %.
:::

:::attention
De $50$ % à $60$ %, le ratio gagne $10$ **points**, et augmente de $20$ %. Les deux phrases sont justes ; une seule des deux est comprise par ton lecteur.
:::

Un ratio monte de deux façons : le haut grossit, ou le bas fond. Une société qui perd de l'argent voit ses capitaux propres baisser : son ratio monte sans qu'elle emprunte un euro.

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
Entre fin 2024 et fin 2025, les emprunts de L'Oréal passent de 6 568,4 à 10 118,6 M€. Qui s'arrête là conclut que le groupe s'endette. Or sa trésorerie passe de 4 052,3 à 9 865,0 M€. Dettes de location comprises, la dette nette **baisse** : 4 442,7 puis 2 051,0 M€. Une seule des deux lignes raconte l'histoire à l'envers. Ce sont des chiffres pour apprendre à lire, pas un avis sur l'action.
:::

:::point id=P4 type=nombre reponse="55" unite="%"
Exemple fictif, en M€. Dette nette $110$, capitaux propres part du groupe $180$, intérêts minoritaires $20$. Quel est le ratio d'endettement, en pourcentage ?
:::

## Comme en entretien {#S5}

Avant de calculer, dis ce que tu appelles « dette ». C'est déjà la moitié de la réponse.

:::exemple titre="Trente millions de plus ?"
Halverine (exemple fictif) veut emprunter $30$ M€ pour payer des machines. La banque n'accepte pas plus de $70$ € de dette nette pour $100$ € de capitaux propres, loyers futurs compris. Emprunts $112$, dettes de location $50$, trésorerie $16$, capitaux propres $246$. Que répondre ?

--- solution ---

1. **Comment y penser.** L'argent sera dépensé tout de suite : la dette nette monte de $30$.
2. $112 + 50 - 16 + 30 = 176$, et $\dfrac{176}{246} \approx 71{,}5$ %. C'est au-dessus de la limite.
3. **À voix haute.** « Non : on passerait à soixante et onze et demi pour cent. Sans compter les loyers, on serait à cinquante et un, et j'aurais dit oui. »
:::

:::exemple titre="Acheter une société, c'est hériter de ses dettes"
Halverine paie $60$ M€ pour Lentivoire. Dans la société, elle trouve $6$ M€ en banque, $8$ M€ d'emprunts et $4$ M€ de dettes de location. De combien sa dette nette monte-t-elle ? (Exemple fictif.)

--- solution ---

1. **Comment y penser.** Suis la caisse, puis les dettes.
2. La caisse perd $60$ et gagne $6$ ; les dettes gagnent $8 + 4 = 12$.
3. $60 - 6 + 12 = 66$ M€.
4. **À voix haute.** « Soixante-six millions : le prix, moins l'argent trouvé dedans, plus les dettes reprises. »
:::

:::resume
- Quatre blocs : ce qui dure, ce qui tourne, ce que les propriétaires ont mis, ce que des financeurs ont prêté.
- BFR : stocks et créances, moins dettes de l'activité. Dis ce que tu fais des provisions.
- Écart d'acquisition : prix payé moins **part** des actifs nets. On ne l'amortit pas, on le déprécie, et aucun argent ne sort.
- Dette nette : emprunts, plus dettes de location, moins trésorerie. Précise toujours « avec » ou « sans » location.
- Ratio d'endettement : dette nette sur capitaux propres totaux. Il monte aussi quand le bas fond.
- Points et pour cent ne sont pas la même chose.
:::

:::references
- [vernimmen] couvre : le regroupement des postes du bilan, la dette financière nette et l'écart d'acquisition dans la présentation française.
- [openstax-finance] couvre : les ratios d'endettement et la lecture du bilan, en anglais.
- [loreal-urd-2025] couvre : le bilan consolidé 2024 et 2025, les emprunts, les dettes de location et la dette nette.
- [cfa-programme] couvre : le thème de l'analyse des bilans, vue d'ensemble, en anglais.
:::
