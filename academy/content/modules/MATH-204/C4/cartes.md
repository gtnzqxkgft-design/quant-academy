## La balançoire {#S1}

:::mission ref=K01 kp=MATH-204.C4:resonance retour=S8 titre="Pousser au bon moment"
Tu es au parc. L'enfant crie « plus haut ! », et tu as déjà mal aux bras.
--- apres ---
Une petite force, répétée au bon rythme, produit un mouvement énorme. Une radio s'en sert, un pont s'en protège. La même équation dit quand cela arrive, et jusqu'où ça monte.
:::

:::predire ref=K28 kp=MATH-204.C4:somme titre="Une heure plus tard"
Deux départs très différents, un seul moteur.
--- apres ---
Un système freiné **oublie** son départ. Il ne se souvient que de ce qui le pousse encore.
:::

## Copier la forme {#S2}

:::classer ref=K06 kp=MATH-204.C4:essai titre="Dis-moi ce qui te pousse"
$K$, $A$ et $B$ sont des nombres à trouver ensuite.
:::

:::carte ref=K02/1 kp=MATH-204.C4:essai lire=prop-forme titre="Une force constante"
Le cas le plus simple : un poids posé sur un ressort.
:::

:::carte ref=K03/1 kp=MATH-204.C4:essai titre="Une force exponentielle"
Remplace, simplifie par l'exponentielle, résous.
:::

:::piege ref=K04 kp=MATH-204.C4:essai confiance=oui titre="Un cosinus suffit-il ?"
Le second membre ne contient qu'un cosinus. Regarde bien le membre de gauche.
--- apres ---
$y'$ fabrique un sinus que rien n'efface. On prend toujours **le couple** cosinus et sinus.
:::

:::carte ref=K05/1 kp=MATH-204.C4:essai titre="Sans frottement, c'est plus court"
Pas de terme en $y'$ : cette fois, le cosinus seul suffit.
:::

:::recap refs=P1,K03/2,K05/2 titre="Trouver le coefficient"
:::

## Ce qui passe, ce qui reste {#S3}

:::carte ref=K07 kp=MATH-204.C4:somme lire=prop-structure titre="Toutes les solutions"
Tu connais une solution. Il t'en manque une infinité.
:::

:::estompe ref=K08 kp=MATH-204.C4:somme montrer=0 titre="La constante d'abord"
**L'idée** : la solution forcée, puis les deux conditions de départ.
--- etape but="La solution constante" ---
$2K = 10$, donc $K = 5$.
--- etape but="La position" ---
$5 + A + B = 7$, donc $A + B = 2$.
--- etape but="La vitesse" ---
$-A - 2B = -3$ avec $B = 2 - A$ : $A - 4 = -3$, donc $A = 1$.
:::

:::carte ref=K09/1 kp=MATH-204.C4:somme figure=transitoire lire=def-regime titre="Le début, puis la suite"
Au début, tout se mélange. Puis le mouvement se range.
:::

:::recap refs=P2,K09/2,K29/1 titre="Après un long moment"
:::

## Un seul calcul, avec i {#S4}

:::carte ref=K10 kp=MATH-204.C4:complexe titre="Le cosinus est une ombre"
Un point tourne sur un cercle. Son ombre au sol va et vient.
:::

:::carte ref=K11/1 kp=MATH-204.C4:complexe titre="Dériver sans y penser"
Avec une exponentielle, dériver, c'est multiplier.
:::

:::carte ref=K30/1 kp=MATH-204.C4:complexe titre="Ce qui est réel"
Trois termes à gauche. Deux donnent un nombre réel, un seul un nombre imaginaire.
:::

:::estompe ref=K12 kp=MATH-204.C4:complexe montrer=0 titre="Du cosinus à l'amplitude"
**L'idée** : calculer avec $e^{2it}$, puis prendre le module.
--- etape but="La partie réelle" ---
$10 + (2i)^2 = 10 - 4 = 6$.
--- etape but="La partie imaginaire" ---
$4 \times 2i = 8i$, donc $b = 8$.
--- etape but="Le module" ---
$\frac{40}{\sqrt{6^2 + 8^2}} = \frac{40}{10} = 4$.
:::

:::carte ref=K13/1 kp=MATH-204.C4:complexe figure=triangle titre="Le module est un côté"
Les deux parties se posent à angle droit.
:::

:::recap refs=P3,K30/2 kp=MATH-204.C4:complexe titre="Réel, imaginaire, module"
:::

## L'amplitude {#S5}

:::exemple ref=K14/1 kp=MATH-204.C4:amplitude pourquoi_apres=3 titre="Trois lignes, un résultat"
Exemple : $x'' + 3x' + 6x = 26\cos 5t$. À toi ensuite, avec d'autres nombres.
--- etape but="La partie réelle" ---
$6 - 5^2 = -19$.
--- etape but="La partie imaginaire" ---
$3 \times 5 = 15$.
--- etape but="Le module, puis l'amplitude" ---
$\sqrt{19^2 + 15^2} \approx 24{,}2$, donc $\frac{26}{24{,}2} \approx 1{,}07$.
:::

:::carte ref=K25/1 kp=MATH-204.C4:amplitude lire=prop-amplitude titre="Avec une vraie masse"
Un coefficient devant $x''$, et tout le monde se trompe au même endroit.
:::

:::recap refs=P4,K14/2 kp=MATH-204.C4:amplitude titre="Deux amplitudes"
:::

## La résonance {#S6}

:::manipuler modele=secante f="300/sqrt((27-x^2)^2+4*x^2)" lettre=x a=1 a_min=0 a_max=8 a_pas=0.5 h=1 h_crans=0.5,1 x_min=0 x_max=9 y_min=0 y_max=36 sans=formule masquer=taux nom_x="pulsation (rad/s)" nom_y=amplitude unite_y=cm ref=K15 kp=MATH-204.C4:resonance titre="Cherche le sommet"
Fais glisser le point $a$. La tangente te dit si ça monte encore.
--- apres ---
Tout ingénieur connaît cette courbe. Il la trace **avant** de construire, pour savoir où se cache le sommet.
:::

:::classer ref=K17 kp=MATH-204.C4:resonance titre="Une balle au bout d'un élastique"
Essaie pour de vrai si tu as un élastique sous la main.
:::

:::carte ref=K18/1 kp=MATH-204.C4:resonance lire=def-resonance titre="Le rythme dangereux"
Trouve-le sans tracer la courbe.
:::

:::carte ref=K16/1 kp=MATH-204.C4:resonance titre="Seul le frottement résiste"
On secoue exactement au rythme propre. L'un des deux morceaux disparaît.
:::

:::piege ref=K19 kp=MATH-204.C4:resonance confiance=oui titre="L'essai qui échoue"
La méthode marchait très bien jusqu'ici.
--- apres ---
$\cos 3t$ est déjà une solution **libre**. Quand la force parle la langue du système, il répond en grandissant.
:::

:::carte ref=K20/1 kp=MATH-204.C4:resonance figure=croissance titre="Toujours plus haut"
Aucun frottement : rien n'arrête la montée.
:::

:::recap refs=P5,K16/2,K20/2 titre="Au rythme propre"
:::

## La fuir, ou la chercher {#S7}

:::predire ref=K21 kp=MATH-204.C4:reglage titre="« Rompez le pas ! »"
La passerelle est solide. L'officier n'est pas tranquille pour autant.
--- apres ---
Le danger n'est pas le **poids**, mais le **rythme**. Dix personnes au pas secouent plus que cent qui flânent.
:::

:::carte ref=K22/1 kp=MATH-204.C4:reglage titre="Des tours aux radians"
La notice du moteur parle en tours par minute. L'équation, non.
:::

:::carte ref=K23/1 kp=MATH-204.C4:reglage titre="Choisir un ressort"
Tu connais la masse et le rythme voulu.
:::

:::piege ref=K24 kp=MATH-204.C4:reglage confiance=oui titre="Trois plots en magasin"
Le moteur, lui, ne changera pas.
--- apres ---
Au démarrage, le moteur traverse quand même la zone dangereuse. Il faut qu'il la traverse **vite**.
:::

:::predire ref=K27 kp=MATH-204.C4:reglage titre="Tourner le bouton"
Cent voix arrivent dans la même antenne. Tu n'en entends qu'une.
--- apres ---
Même équation, autre décor : la charge remplace la position, et la bobine remplace la masse.
:::

:::recap refs=P6,K22/2,K23/2 titre="Régler un rythme"
:::

## Comme en examen {#S8}

:::carte ref=K26/1 kp=MATH-204.C4:resonance titre="Où est exactement le sommet ?"
Avec du frottement, il n'est pas tout à fait au rythme propre.
:::

:::carte ref=K14/3 kp=MATH-204.C4:amplitude titre="Sans filet"
Réel, imaginaire, module, quotient.
:::

:::carte ref=K29/2 kp=MATH-204.C4:somme titre="Une condition, une équation"
Attention à ce qui s'ajoute au départ.
:::

:::carte ref=K25/2 kp=MATH-204.C4:amplitude titre="Une masse de deux kilos"
Écris les deux morceaux avant toute division.
:::

:::recap refs=K18/3,K05/3,K20/3 kp=MATH-204.C4:resonance titre="Trois calculs d'examen"
:::
