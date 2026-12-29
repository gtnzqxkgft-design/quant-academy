## Combien pour un kiosque ? {#S1}

:::mission ref=K01 kp=REC-202.C2:recit retour=S7 titre="Un kiosque pour la vie"
Un kiosque à journaux, un seul chiffre par an, et une question que se posent tous les acheteurs du monde. Réponds au jugé.
--- apres ---
Un flux sans fin a un prix fini : on le divise par ce qu'on exige. Un DCF n'est que cette idée, année par année.
:::

:::predire ref=K02 kp=REC-202.C2:recit titre="La voisine fleuriste"
En entretien, on ne teste pas tes mots savants. On teste si quelqu'un d'autre te suit.
--- apres ---
Le but d'abord, la méthode ensuite. Le mot **DCF** veut dire « flux de trésorerie ramenés à aujourd'hui ».
:::

## Six phrases {#S2}

:::carte ref=K03 kp=REC-202.C2:recit lire=met-six figure=ligne titre="Six verbes à retenir"
Prévoir, choisir, estimer, ramener, retirer, tester. Suis la figure de gauche à droite, puis reviens à aujourd'hui.
:::

:::carte ref=K04 kp=REC-202.C2:recit titre="Traduire un sigle"
Chaque sigle que tu prononces peut revenir en question. N'en dis aucun que tu ne saurais traduire.
:::

:::classer ref=K05 kp=REC-202.C2:recit titre="Corrige-les"
Deux phrases sonnent bien et sont fausses. Une est juste.
:::

:::carte ref=K06/1 kp=REC-202.C2:actualiser lire=def-ramener titre="Ramener à aujourd'hui"
Avec $10$ %, un montant grandit de $\times 1{,}1$ par an. Pour revenir en arrière, on **divise** par $1{,}1$, une fois par année.
:::

:::recap refs=P1,P3,K06/2 kp=REC-202.C2:actualiser titre="Sans regarder"
:::

## L'argent qui rentre {#S3}

:::estompe ref=K07 kp=REC-202.C2:flux montrer=0 titre="Du résultat à la caisse"
**L'idée** : partir du résultat, puis corriger tout ce qui n'est pas de l'argent.
--- etape but="L'impôt" ---
$100 \times 0{,}75 = 75$.
--- etape but="Les amortissements" ---
$75 + 30 = 105$.
--- etape but="Les achats et le BFR" ---
$105 - 40 - 10 = 55$ M€.
:::

:::carte ref=K08/1 kp=REC-202.C2:flux lire=def-flux titre="Quatre lignes, dans l'ordre"
Impôt, amortissements, investissements, BFR. Récite-les toujours dans cet ordre : tu n'en oublieras aucune sous la pression.
:::

:::piege ref=K09 kp=REC-202.C2:flux confiance=oui titre="« Vous avez oublié les intérêts »"
Il le dit avec assurance, et il attend ta réaction.
--- apres ---
Un recruteur peut dire une chose fausse exprès. Respire, puis explique ta raison.
:::

:::carte ref=K10/1 kp=REC-202.C2:flux lire=prop-amortissement titre="Dix de plus, et après ?"
La relance la plus célèbre du métier. L'amortissement n'est qu'une écriture, mais il fait baisser l'impôt.
:::

:::carte ref=K11 kp=REC-202.C2:flux titre="Grandir peut vider la caisse"
Beaucoup de jeunes sociétés font faillite en pleine croissance. Cherche où dort l'argent.
:::

:::recap refs=P2,K08/2,K10/2 titre="Le flux, de tête"
:::

## Tout ce qui vient après {#S4}

:::predire ref=K14 kp=REC-202.C2:finale titre="Cinq ans, et le reste"
On prévoit cinq années. Mais l'entreprise continue ensuite.
--- apres ---
Dis ce poids avant qu'on te le demande : « les trois quarts de ma valeur viennent d'après la cinquième année ».
:::

:::carte ref=K12/1 kp=REC-202.C2:finale lire=prop-finale titre="Un flux qui grandit sans fin"
$$\text{valeur finale} = \frac{\text{flux suivant}}{\text{taux} - \text{croissance}}$$
Sans croissance, tu retrouves le kiosque du début.
:::

:::exemple ref=K13/1 kp=REC-202.C2:finale pourquoi_apres=2 titre="L'autre chemin : un multiple"
Exemple : EBITDA de $110$ M€, multiple de $9$, flux suivant de $66$ M€, taux de $9$ %. À toi ensuite.
--- etape but="Par le multiple" ---
$110 \times 9 = 990$ M€.
--- etape but="Par la croissance" ---
Avec $2$ % par an : $\frac{66}{7\,\%} \approx 943$ M€.
--- etape but="Comparer" ---
$990$ et $943$ : les deux chemins se confirment.
:::

:::estompe ref=K15 kp=REC-202.C2:actualiser montrer=0 titre="Un DCF entier sur deux ans"
**L'idée** : chaque montant recule du bon nombre d'années, puis tout s'additionne.
--- etape but="Le premier flux" ---
$110 / 1{,}1 = 100$.
--- etape but="La valeur finale" ---
$1\,210 / 1{,}21 = 1\,000$.
--- etape but="Le total" ---
$100 + 100 + 1\,000 = 1\,200$ M€.
:::

:::piege ref=K16 kp=REC-202.C2:finale confiance=oui titre="Six pour cent, pour toujours"
Une belle entreprise, une belle croissance. Et un mot qui devrait t'arrêter.
--- apres ---
Pour toujours, on retient une croissance modeste : rarement plus que celle de l'économie.
:::

:::recap refs=P4,K12/2,K29/1 titre="La valeur finale"
:::

## L'hypothèse qui porte tout {#S5}

:::manipuler modele=secante f="6000/(x-2)" a=10 a_min=5 a_max=10 a_pas=1 h=2 h_crans=1,2 x_min=4 x_max=14 nom_x="taux (%)" nom_y="valeur finale" unite_y=M€ sans=derivee,formule ref=K17 kp=REC-202.C2:porteuse titre="Un seul point de taux"
Place le premier point sur $7$ %, le second sur $8$ %, puis compare les deux valeurs.
--- apres ---
La courbe se redresse à gauche : plus le taux s'approche de la croissance, plus la valeur est fragile.
:::

:::predire ref=K18 kp=REC-202.C2:porteuse titre="La même secousse pour tous"
On bouge **une** hypothèse à la fois, du même pas, et on note l'effet sur la valeur.
--- apres ---
La plus grosse variation désigne l'hypothèse dont il faut parler. C'est elle qui **porte** la valeur.
:::

:::carte ref=K19 kp=REC-202.C2:porteuse lire=met-porteuse titre="Et ensuite ?"
Trouver l'hypothèse ne suffit pas. Il faut en faire une phrase utile.
:::

:::carte ref=K20/1 kp=REC-202.C2:porteuse titre="Un petit point de croissance"
La croissance sans fin a l'air d'un détail. Regarde ce que devient l'**écart**.
:::

:::recap refs=P5,K20/2 titre="Fragile ou solide ?"
:::

## Les relances {#S6}

:::classer ref=K21 kp=REC-202.C2:relances titre="Rafale"
Le recruteur enchaîne, une seconde par question.
:::

:::carte ref=K22/1 kp=REC-202.C2:relances lire=met-controle titre="Le contrôle en dix secondes"
Un DCF sort un chiffre. Un multiple dit s'il est raisonnable.
:::

:::carte ref=K23 kp=REC-202.C2:relances titre="Le double des autres"
Ton contrôle vient de sonner. Pas de panique, mais pas d'excuse non plus.
:::

:::piege ref=K25 kp=REC-202.C2:relances confiance=oui titre="Au dixième de million près"
Un candidat sérieux, un tableur impeccable, une conclusion qui fait sourire.
--- apres ---
Arrondis, donne une fourchette, dis ce qui la fait bouger. C'est cela, être précis.
:::

:::recap refs=P6,K22/2,K27/1 titre="Avant l'entretien"
:::

## Comme en entretien {#S7}

:::carte ref=K30 kp=REC-202.C2:recit titre="Une minute déjà"
Mets un minuteur la prochaine fois que tu t'entraînes à voix haute. Deux minutes passent très vite.
:::

:::carte ref=K28 kp=REC-202.C2:relances titre="Une chaîne, pas un mot"
Cause, mécanisme, effet. Une bonne réponse relie les trois.
:::

:::carte ref=K24 kp=REC-202.C2:relances titre="Quand ne pas s'en servir"
Connaître un outil, c'est aussi savoir quand le ranger.
:::

:::carte ref=K26 kp=REC-202.C2:relances titre="Choisir son camp ?"
La question ressemble à un piège. Elle cherche surtout à savoir comment tu travailles.
:::

:::recap refs=K12/3,K27/2,K29/2 titre="Trois calculs, sans papier"
:::
