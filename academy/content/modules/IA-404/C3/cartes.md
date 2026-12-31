## Une seule plage {#S1}

:::mission ref=K01 kp=IA-404.C3:famille retour=S5 titre="Une seule plage"
Un entrepôt, deux camions par jour. Tu places l'unique personne de la réception.
--- apres ---
**Résumer oblige à choisir ce que l'on rate.** Une plage serrée oublie un camion. Une plage très large paie des heures vides. La moyenne, elle, peut tomber là où il ne se passe rien. Le sens de la divergence décide lequel de ces défauts coûte cher.
:::

:::predire ref=K02 kp=IA-404.C3:ecart titre="Deux météos ratées"
Deux annonces fausses, deux villes.
--- apres ---
**L'écart entre deux lois a un sens.** De la réalité à l'annonce, il vaut environ 1,6 pour Anna et 0,6 pour Bilal. On le nomme divergence de Kullback-Leibler, notée KL.
:::

## L'écart entre deux lois {#S2}

:::exemple ref=K03/3 kp=IA-404.C3:ecart pourquoi_apres=1 titre="Une moyenne de logarithmes"
q = (0,9 ; 0,1) et p = (0,3 ; 0,7). q tire, p est ce que l'on croit.
--- etape but="Les rapports" ---
$\ln(0{,}9/0{,}3) \approx 1{,}1$ et $\ln(0{,}1/0{,}7) \approx -1{,}95$.
--- etape but="La moyenne sous q" ---
$0{,}9 \times 1{,}1 - 0{,}1 \times 1{,}95 = 0{,}795$. Le terme négatif pèse peu : q tire rarement ce résultat.
:::

:::carte ref=K04 kp=IA-404.C3:ecart lire=def-kl titre="Jugé impossible"
Et pourtant, il arrive.
:::

:::carte ref=K05 kp=IA-404.C3:ecart titre="L'écart, en code"
Deux listes de chances entrent, un nombre sort.
:::

:::estompe ref=K06 kp=IA-404.C3:ecart montrer=0 titre="Jamais négatif : la preuve"
**L'idée** : la courbe du logarithme reste sous sa tangente en 1.
--- etape but="Un terme" ---
On remplace $t$ par un rapport de chances.
--- etape but="La somme" ---
Deux lois, deux totaux.
--- etape but="L'égalité" ---
Quand ne perd-on rien, dans aucun terme ?
:::

:::manipuler ref=K08 kp=IA-404.C3:ecart modele=fonction famille=affine m=0.05 p=0 x=10 x_min=0 x_max=100 x_pas=1 y_min=0 y_max=5 niveau=2 nom_x="coordonnées" nom_y="écart total" sans=formule,racines masquer=antecedent titre="De petits ratés s'ajoutent"
Ajoute des coordonnées. Où l'écart total atteint-il 2 ?
--- apres ---
**Une petite erreur, répétée, devient grande.** Une image a des milliers de coordonnées : un écart faible sur chacune peut donner un total énorme.
:::

:::piege ref=K07 kp=IA-404.C3:ecart confiance=oui titre="« Petit aussi »"
Un seul des deux sens a été calculé.
--- apres ---
**Écris toujours les deux lois dans l'ordre.** « La divergence entre q et p » ne suffit pas : qui tire, et qui croit ?
:::

:::recap refs=P1,K03/1 kp=IA-404.C3:ecart titre="L'écart"
:::

## L'écart entre deux cloches {#S3}

:::predire ref=K09 kp=IA-404.C3:cloches titre="Trop large, ou trop étroite ?"
Une cloche est une loi normale. Sa largeur est son écart-type.
--- apres ---
**Déborder coûte plus que rétrécir**, quand c'est q qui tire. Ses tirages lointains tombent là où p n'attend presque rien.
:::

:::estompe ref=K11 kp=IA-404.C3:cloches montrer=0 titre="La formule, pas à pas"
**L'idée** : une moyenne sous q, morceau par morceau.
--- etape but="Le morceau de q" ---
Un carré, divisé par sa propre moyenne.
--- etape but="Le morceau de p" ---
Un carré, sans retirer la moyenne.
--- etape but="Lire le résultat" ---
Chaque terme punit un défaut.
:::

:::exemple ref=K10/3 kp=IA-404.C3:cloches pourquoi_apres=1 titre="Moyenne 2, variance 3"
On compare cette cloche à la cloche standard : moyenne 0, variance 1.
--- etape but="Le haut" ---
$2^2 + 3 - 1 - 1{,}1 = 4{,}9$.
--- etape but="La moitié" ---
$4{,}9 / 2 = 2{,}45$. Le décalage apporte 2 à lui seul. La largeur n'apporte que 0,45.
:::

:::carte ref=K12 kp=IA-404.C3:cloches lire=prop-cloche titre="Un écart négatif ?"
Le programme tourne, et il se trompe.
:::

:::carte ref=K13 kp=IA-404.C3:cloches titre="Un cent-millième"
Un écart réel, pour une seule coordonnée.
:::

:::piege ref=K15 kp=IA-404.C3:cloches confiance=oui titre="Des euros aux centimes"
Tous les nombres grossissent.
--- apres ---
**L'écart compare des lois, pas des unités.** Attention : en centimes, p n'est plus la cloche standard. La formule courte ne s'applique plus telle quelle.
:::

:::recap refs=P2,K10/1 kp=IA-404.C3:cloches titre="Les cloches"
:::

## Une borne sous la vérité {#S4}

:::predire ref=K17 kp=IA-404.C3:borne titre="Trente interrupteurs"
Tu vois la lumière, pas les boutons.
--- apres ---
**La somme exacte devient vite hors de portée.** Dix interrupteurs de plus, et il faut mille fois plus de termes. On cherche donc une quantité calculable, placée sous la vérité.
:::

:::exemple ref=K16/3 kp=IA-404.C3:borne pourquoi_apres=1 titre="Une borne à la main"
$p(x, z)$ vaut 0,3 puis 0,1. q donne 0,6 puis 0,4.
--- etape but="Les logarithmes" ---
$\ln(0{,}3/0{,}6) \approx -0{,}69$ et $\ln(0{,}1/0{,}4) \approx -1{,}39$.
--- etape but="La moyenne sous q" ---
$-0{,}414 - 0{,}556 = -0{,}97$. La vérité est $\ln 0{,}4 \approx -0{,}92$ : un peu au-dessus.
:::

:::estompe ref=K18 kp=IA-404.C3:borne montrer=0 titre="Ce qui manque à la borne"
**L'idée** : couper $p(x, z)$ en deux, puis faire la moyenne.
--- etape but="Couper" ---
D'abord x, puis z.
--- etape but="Le morceau fixe" ---
Dépend-il de z ?
--- etape but="Le morceau qui varie" ---
Tu as déjà vu ce rapport, dans l'autre sens.
:::

:::carte ref=K19 kp=IA-404.C3:borne lire=prop-borne titre="La borne, en code"
Deux cas cachés suffisent pour tout vérifier.
:::

:::carte ref=K20 kp=IA-404.C3:borne titre="La borne monte"
Le modèle, lui, n'a pas bougé.
:::

:::carte ref=K22 kp=IA-404.C3:borne titre="La méthode entière"
On l'appelle inférence variationnelle : approcher une loi en réglant une loi plus simple.
:::

:::piege ref=K21 kp=IA-404.C3:borne confiance=oui titre="−57 contre −60"
Le tableau classe les modèles par leur borne.
--- apres ---
Comment trancher ? **Estime l'écart sur un petit cas où la somme exacte est possible.** Sinon, dis que tu compares des bornes.
:::

:::recap refs=P3,K16/1 kp=IA-404.C3:borne titre="La borne"
:::

## La meilleure d'une famille {#S5}

:::exemple ref=K23/3 kp=IA-404.C3:famille pourquoi_apres=1 titre="Couvrir les deux bosses"
Deux bosses en −5 et 5, chacune de variance 1. On minimise KL(p‖q).
--- etape but="La distance au centre" ---
$5^2 = 25$.
--- etape but="La variance totale" ---
$25 + 1 = 26$, soit une largeur d'environ 5. Au centre, là où cette cloche est la plus haute, p ne tire presque jamais.
:::

:::classer ref=K24 kp=IA-404.C3:famille titre="Quelle divergence a choisi ?"
Trois cloches, un même paysage à deux bosses.
:::

:::carte ref=K25 kp=IA-404.C3:famille titre="Choisir, en code"
On essaie toute la famille, on garde la plus proche.
:::

:::carte ref=K26 kp=IA-404.C3:famille lire=prop-etroit titre="Deux grandeurs liées"
Le vrai nuage est allongé, en diagonale. Les cloches indépendantes ne savent pas se pencher.
:::

:::piege ref=K14 kp=IA-404.C3:famille confiance=oui titre="« Donc mauvaises »"
Le début est une phrase de spécialistes. La fin est de ton collègue.
--- apres ---
**Compte combien de fois la vraie valeur tombe dans la marge annoncée à 95 %.** Si c'est 70 %, la marge est trop étroite ou mal centrée. Regarde aussi l'erreur moyenne : proche de 0, elle désigne plutôt la largeur.
:::

:::recap refs=P4,K23/1 kp=IA-404.C3:famille titre="Le choix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C3:ecart titre="« Sans formule ? »"
Le tableau est effacé.
--- apres ---
Ajoute un exemple : **« Croire une chose impossible, puis la voir arriver, coûte l'infini. »** L'ordre des deux lois devient alors évident.
:::

:::predire ref=K28 kp=IA-404.C3:cloches titre="« Et si elle rétrécit ? »"
Il dessine une cloche de plus en plus fine.
--- apres ---
Pour raisonner, **regarde chaque terme séparément** : $s^2$ disparaît, −1 reste, le logarithme l'emporte.
:::

:::carte ref=K29 kp=IA-404.C3:borne titre="« Pourquoi une borne ? »"
Elle attend une raison, pas un nom de méthode.
:::

:::carte ref=K30 kp=IA-404.C3:famille titre="« ± 2, vraiment ? »"
Le client va décider avec ce nombre.
:::

:::recap refs=K10/2,K16/2 kp=IA-404.C3:borne titre="Avant de partir"
:::
