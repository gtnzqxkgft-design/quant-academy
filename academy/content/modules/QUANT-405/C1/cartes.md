## La paire de rêve {#S1}

:::mission ref=K01 kp=QUANT-405.C1:faux retour=S3 figure=proches titre="La paire de rêve"
Deux courbes collées pendant un an. Ne regarde pas encore la suite.
--- apres ---
Chercher longtemps finit toujours par payer… **en faux espoirs**. Il faut une méthode, et une raison.
:::

:::predire ref=K02 kp=QUANT-405.C1:distance titre="20 € contre 400 €"
Peut-on les comparer ?
--- apres ---
On divise chaque prix par le **premier**. On compare alors des parcours.
:::

## Mesurer la ressemblance {#S2}

:::estompe ref=K03 kp=QUANT-405.C1:distance montrer=0 titre="Deux parcours, une distance"
**L'idée** : même départ, puis écarts au carré.
--- etape but="A ramenée à 1" ---
Divise par 50.
--- etape but="B ramenée à 1" ---
Divise par 200.
--- etape but="La distance" ---
Une seule date compte ici.
:::

:::carte ref=K04 kp=QUANT-405.C1:distance titre="La distance en Python"
Même recette pour les deux listes.
:::

:::manipuler ref=K07 kp=QUANT-405.C1:distance modele=fonction famille=trinome a=0.5 b=-0.5 c=0 x=2 x_min=0 x_max=15 x_pas=1 niveau=45 y_min=0 y_max=110 nom_x="actions" nom_y="paires" sans=racines,delta,sommet,formule masquer=antecedent titre="Le nombre qui s'emballe"
Regarde la courbe se redresser.
:::

:::carte ref=K05 kp=QUANT-405.C1:distance titre="La plus proche de toutes"
Trois actions, trois paires.
:::

:::exemple ref=K06/2 kp=QUANT-405.C1:distance pourquoi_apres=1 titre="Compter les paires"
Avec 12 actions.
--- etape but="Choisir deux fois" ---
$12 \times 11 = 132$.
--- etape but="Sans compter double" ---
$132 \div 2 = 66$ paires.
:::

:::recap refs=P1,K06/1 kp=QUANT-405.C1:distance titre="Parcours et paires"
:::

## Les faux espoirs {#S3}

:::predire ref=K08 kp=QUANT-405.C1:faux titre="Mille paires sans lien"
Le test se trompe rarement. Mais tu le lances mille fois.
--- apres ---
Avec $M$ essais au seuil $\alpha$, le hasard en valide environ $M\alpha$.
:::

:::estompe ref=K09 kp=QUANT-405.C1:faux montrer=0 titre="Que vaut une paire validée ?"
**L'idée** : compter les vraies et les fausses qui passent.
--- etape but="Les vraies" ---
Le test en repère la moitié.
--- etape but="Les fausses" ---
5 % des mille autres.
--- etape but="Le mélange" ---
Vraies, sur toutes celles qui passent.
:::

:::carte ref=K10 kp=QUANT-405.C1:faux titre="Partager le seuil"
Cinq tests, un seul seuil à partager.
:::

:::piege ref=K12 kp=QUANT-405.C1:faux confiance=oui titre="Cent quatre paires !"
Compare avec ce que donnerait le hasard.
--- apres ---
Un résultat vaut-il quelque chose sans son point de comparaison ? Toujours calculer $M\alpha$ d'abord.
:::

:::recap refs=P2,K13/1 kp=QUANT-405.C1:faux titre="Plus d'essais, plus de preuves"
:::

## Une raison de revenir {#S4}

:::predire ref=K14 kp=QUANT-405.C1:raison titre="La banque et le yaourt"
Qu'est-ce qui les relie ?
--- apres ---
Un écart se referme quand une **force** ramène les deux prix : mêmes clients, mêmes coûts.
:::

:::classer ref=K15 kp=QUANT-405.C1:raison titre="Solide, fragile, aucune"
Imagine une mauvaise nouvelle : touche-t-elle les deux ?
:::

:::carte ref=K16 kp=QUANT-405.C1:raison titre="Trier par métier"
Avant tout calcul de distance.
:::

:::exemple ref=K17/2 kp=QUANT-405.C1:raison figure=tri pourquoi_apres=1 titre="Ce que le tri enlève"
50 actions, 5 métiers de 10 actions.
--- etape but="Un métier" ---
$10 \times 9 \div 2 = 45$ paires.
--- etape but="Tous les métiers" ---
$5 \times 45 = 225$, au lieu de 1 225.
:::

:::piege ref=K18 kp=QUANT-405.C1:raison confiance=oui titre="Trop proches"
Que gagnes-tu si l'écart ne s'ouvre jamais ?
--- apres ---
La plus petite distance est-elle la meilleure ? Non : il faut des écarts plus grands que les frais.
:::

:::recap refs=P3,K19/1 kp=QUANT-405.C1:raison titre="Quatre ordres à payer"
:::

## Choisir avant, mesurer après {#S5}

:::predire ref=K20 kp=QUANT-405.C1:calendrier titre="Juge et partie"
Les mêmes années servent deux fois.
--- apres ---
Une période pour **choisir**, la suivante pour **mesurer**. Jamais la même.
:::

:::estompe ref=K21 kp=QUANT-405.C1:calendrier montrer=0 figure=calendrier titre="Le calendrier"
**L'idée** : le choix d'abord, la mesure ensuite.
--- etape but="Le premier départ" ---
Juste après la première année.
--- etape but="Les mois négociés" ---
Tous, sauf ceux du premier choix.
--- etape but="Les tours" ---
Six mois chacun.
:::

:::carte ref=K22 kp=QUANT-405.C1:calendrier titre="Une tranche au bon endroit"
Quelles colonnes connais-tu ?
:::

:::piege ref=K23 kp=QUANT-405.C1:calendrier confiance=oui titre="Les absentes"
Qui n'est plus dans la liste ?
--- apres ---
Que cache une base sans faillites ? Les pires pertes d'une stratégie de paires.
:::

:::recap refs=P4,K24/1 kp=QUANT-405.C1:calendrier titre="Compter les tours"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-405.C1:calendrier lire=def-formation titre="De la base à l'ordre"
Quelle étape ne peut pas attendre ?
:::

:::carte ref=K26 kp=QUANT-405.C1:calendrier titre="Le programme complet"
Il choisit, sans jamais regarder la suite.
:::

:::piege ref=K28 kp=QUANT-405.C1:distance confiance=oui titre="0,9, et pourtant"
Deux idées à ne pas confondre.
--- apres ---
Bouger ensemble, est-ce rester ensemble ? Non : la corrélation ignore les petites différences qui s'accumulent.
:::

:::carte ref=K29 kp=QUANT-405.C1:calendrier titre="Des paires au hasard"
À quoi sert un adversaire idiot ?
:::

:::carte ref=K27 kp=QUANT-405.C1:raison titre="« Pourquoi une raison ? »"
Ta phrase, en entretien.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-405.C1:calendrier titre="Les faux qui restent"
:::
