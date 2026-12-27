## Les briques {#S1}

:::mission ref=K01 kp=MATH-103.C4:produit retour=S5 titre="Ton prix monte, tes ventes baissent"
Deux nombres bougent en même temps, l'un dans le bon sens, l'autre dans le mauvais. Lequel l'emporte ?
--- apres ---
$500$ objets gagnent $2$ €, et $30$ objets à $20$ € disparaissent. Chaque facteur bouge **pendant que l'autre attend**, puis on additionne. Ce sera la règle du produit.
:::

:::manipuler modele=secante f="x^3" a=1 a_min=1 a_max=4 a_pas=1 h=0.1 h_crans=0.001,0.01,0.1 x_min=0 x_max=5 masquer=derivee ref=K02 kp=MATH-103.C4:puissances titre="Devine la pente suivante"
Relève la pente en $1$, en $2$, en $3$ et en $4$, avec le plus petit $h$. Puis cherche la règle qui les relie.
--- apres ---
Tu viens de faire ce que font les mathématiciens : quelques essais, un motif, une règle. Il reste à la prouver.
:::

:::carte ref=K03 kp=MATH-103.C4:puissances lire=prop-puissance titre="La règle des puissances"
La dérivée de $x^n$ est $nx^{n-1}$ : l'exposant **descend** devant, et perd $1$ en haut. Pour $x^2$ : $2x$. Pour $x^3$ : $3x^2$. Pour $x$ lui-même : $1$.
:::

:::estompe ref=K04 kp=MATH-103.C4:puissances montrer=0 titre="D'où vient l'exposant devant : la preuve"
**L'idée** : dans le développement de $(a + h)^n$, un seul groupe de termes compte.
--- etape but="Diviser par h" ---
$\dfrac{3a^2h + 3ah^2 + h^3}{h} = 3a^2 + 3ah + h^2$.
--- etape but="Passer à la limite" ---
Il reste $3a^2$.
--- etape but="Comprendre pour n quelconque" ---
$a^{n-1}h$ apparaît une fois par parenthèse, donc $n$ fois. Tout le reste contient $h^2$ et disparaît : $na^{n-1}$.
:::

:::piege ref=K05 kp=MATH-103.C4:puissances confiance=oui titre="Et le nombre tout seul ?"
--- apres ---
Une constante ne bouge pas : sa dérivée est $0$. C'est ainsi que les coûts fixes disparaissent d'un coût marginal.
:::

:::carte ref=K06 kp=MATH-103.C4:puissances lire=prop-somme titre="Terme par terme"
La dérivée d'une somme est la somme des dérivées. Un nombre qui multiplie **reste devant** : la dérivée de $7x^2$ est $7 \times 2x$. Un polynôme se dérive donc terme par terme, sans jamais revenir à la définition.
:::

:::carte ref=K07 kp=MATH-103.C4:puissances titre="À toi, sans aide : une racine et un inverse"
Deux dérivées du chapitre précédent, à ressortir de mémoire. Surveille le signe.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## Le produit et le quotient {#S2}

:::predire ref=K08 kp=MATH-103.C4:produit titre="Le rectangle qui grandit"
Fais un croquis : le rectangle, puis ce que l'on ajoute autour.
--- apres ---
Un produit $u \times v$ est l'aire d'un rectangle. Quand les deux côtés bougent un peu, l'aire gagne **deux bandes**. Le coin est si petit qu'il disparaît à la limite.
:::

:::carte ref=K09 kp=MATH-103.C4:produit lire=prop-produit figure=rectangle titre="La règle du produit"
$(uv)' = u'v + uv'$. Le premier bouge et le second attend ; puis le second bouge et le premier attend. Une bande chacun.
:::

:::piege ref=K10 kp=MATH-103.C4:produit confiance=oui titre="La règle que tout le monde invente"
--- apres ---
« La dérivée d'un produit est le produit des dérivées » est l'erreur la plus fréquente de tout le chapitre. Un contre-exemple suffit à s'en débarrasser : $x \times x$ donnerait $1$ au lieu de $2x$.
:::

:::estompe ref=K11 kp=MATH-103.C4:produit montrer=0 titre="La règle du produit : la preuve"
**L'idée** : faire bouger un facteur à la fois, en ajoutant une étape au milieu.
--- etape but="Factoriser le premier morceau" ---
$u(a+h)v(a+h) - u(a+h)v(a) = u(a+h)\,[v(a+h) - v(a)]$. L'autre morceau donne $v(a)\,[u(a+h) - u(a)]$.
--- etape but="Reconnaître les taux" ---
En divisant par $h$, les deux crochets deviennent des taux : ils tendent vers $v'(a)$ et $u'(a)$.
--- etape but="Passer à la limite" ---
$u(a+h)$ tend vers $u(a)$, car $u$ est continue. Total : $u(a)v'(a) + v(a)u'(a)$.
:::

:::carte ref=K12 kp=MATH-103.C4:produit titre="À toi, sans aide : un produit"
Écris $u$, $v$, $u'$ et $v'$ avant de commencer. Quatre petits calculs, puis un seul assemblage.
:::

:::carte ref=K13 kp=MATH-103.C4:quotient lire=prop-quotient titre="La règle du quotient"
$\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$. Le haut commence : on dérive d'abord $u$. Un signe **moins** au milieu, et le bas au carré.
:::

:::estompe ref=K14 kp=MATH-103.C4:quotient montrer=0 titre="Un quotient, ligne par ligne"
Garde les parenthèses jusqu'à la fin : c'est là que tout se joue.
--- etape but="Le premier produit" ---
$u'v = 2(x - 3) = 2x - 6$.
--- etape but="Le numérateur entier" ---
$2x - 6 - (2x + 1) = -7$.
--- etape but="Assembler" ---
$f'(x) = \dfrac{-7}{(x - 3)^2}$.
:::

:::piege ref=K15 kp=MATH-103.C4:quotient confiance=oui titre="Une pente dans le mauvais sens"
--- apres ---
Regarde toujours si la fonction monte ou descend : le signe de ta dérivée doit le dire aussi. Ce contrôle prend trois secondes et attrape la moitié des erreurs.
:::

:::pont ref=K16 kp=MATH-103.C4:produit domaine=finance titre="La recette d'un club"
Recette = prix × quantité. C'est un rectangle, et ses deux côtés bougent.
--- apres ---
Avant d'augmenter un prix, une entreprise compare ces deux bandes : ce que rapporte la hausse, ce que coûtent les clients perdus.
:::

:::recap refs=P2,K06 titre="Sans regarder"
:::

## L'une dans l'autre {#S3}

:::predire ref=K17 kp=MATH-103.C4:composee titre="De dollars en euros"
Deux conversions s'enchaînent, comme deux roues dentées.
--- apres ---
Une roue entraîne l'autre : les vitesses se **multiplient**. C'est toute l'idée de la règle qui vient.
:::

:::classer ref=K18 kp=MATH-103.C4:composee titre="La machine du dehors"
Prends un nombre au hasard et calcule. La dernière touche que tu presses, c'est la machine du dehors.
:::

:::carte ref=K19 kp=MATH-103.C4:composee lire=prop-composee figure=engrenages titre="La règle de la composée"
La dérivée de $f(u(x))$ est $f'(u(x)) \times u'(x)$ : on dérive le **dehors** sans toucher au dedans, puis on multiplie par la vitesse du **dedans**.
:::

:::piege ref=K20 kp=MATH-103.C4:composee confiance=oui titre="Le dedans marche à reculons"
--- apres ---
Le facteur oublié est l'erreur de cette section. Après chaque composée, demande : « et la vitesse du dedans, où est-elle ? »
:::

:::estompe ref=K21 kp=MATH-103.C4:composee montrer=0 titre="Une racine autour d'un carré"
Le dehors, le dedans, le produit. Dans cet ordre.
--- etape but="Dériver le dehors" ---
$\sqrt{u}$ a pour dérivée $\dfrac{1}{2\sqrt{u}}$.
--- etape but="Dériver le dedans" ---
$x^2 + 9$ a pour dérivée $2x$.
--- etape but="Multiplier" ---
$\dfrac{1}{2\sqrt{x^2+9}} \times 2x = \dfrac{x}{\sqrt{x^2+9}}$.
:::

:::carte ref=K22 kp=MATH-103.C4:composee titre="À toi, sans aide : un inverse"
Tu pourrais employer la règle du quotient. La composée va deux fois plus vite.
:::

:::pont ref=K23 kp=MATH-103.C4:composee domaine=physique titre="Le froid qui monte avec toi"
La température dépend de l'altitude. L'altitude dépend du temps.
--- apres ---
Degrés par mètre, multipliés par mètres par heure : des degrés par heure. Les unités se simplifient toutes seules, et te disent si tu as bien enchaîné.
:::

:::recap refs=P3,K13 titre="Sans regarder"
:::

## Exponentielle et logarithme {#S4}

:::manipuler modele=secante f="e^x" a=2 a_min=-2 a_max=2 a_pas=0.5 h=0.1 h_crans=-0.1,0.001,0.1 x_min=-3 x_max=2.5 ref=K24 kp=MATH-103.C4:exponentielle titre="Hauteur et pente"
Promène le point sur la courbe de $e^x$. À chaque arrêt, compare $f(a)$ et le nombre dérivé.
--- apres ---
Hauteur égale pente, partout. Plus il y en a, plus ça pousse vite : c'est la courbe des intérêts continus.
:::

:::carte ref=K25 kp=MATH-103.C4:exponentielle lire=prop-exp titre="L'exponentielle, sa propre dérivée"
La dérivée de $e^x$ est $e^x$. Avec un dedans $u$ : la dérivée de $e^{u}$ est $u' \times e^{u}$. L'exposant ne descend **jamais** devant, seule sa vitesse le fait.
:::

:::piege ref=K26 kp=MATH-103.C4:exponentielle confiance=oui titre="La variable a changé d'étage"
--- apres ---
$x^{10}$ : la variable est en bas, l'exposant descend. $10^x$ : la variable est en haut, on passe par $e$. Regarde toujours **où** se trouve $x$.
:::

:::pont ref=K27 kp=MATH-103.C4:exponentielle domaine=physique titre="Un thé qui refroidit"
Plus il est chaud, plus il perd vite sa chaleur.
--- apres ---
Une vitesse proportionnelle à ce qu'il reste : c'est la signature de l'exponentielle. On la retrouve dans un médicament qui s'élimine, une radioactivité qui baisse, une dette qui grandit.
:::

:::estompe ref=K28 kp=MATH-103.C4:logarithme montrer=0 titre="La pente du logarithme : la preuve"
**L'idée** : dériver une égalité que l'on connaît déjà, et en tirer ce que l'on cherche.
--- etape but="Dériver à gauche" ---
$e^{\ln x} \times D = x \times D$.
--- etape but="Dériver à droite" ---
La dérivée de $x$ est $1$.
--- etape but="Résoudre" ---
$x \times D = 1$, donc $D = \dfrac{1}{x}$.
:::

:::carte ref=K29 kp=MATH-103.C4:logarithme lire=prop-ln titre="La dérivée du logarithme"
La dérivée de $\ln x$ est $\dfrac{1}{x}$, pour $x > 0$. Avec un dedans $u$ positif : la dérivée de $\ln u$ est $\dfrac{u'}{u}$, la vitesse du dedans **divisée par** le dedans.
:::

:::piege ref=K30 kp=MATH-103.C4:logarithme confiance=oui titre="Le trois qui ne sert à rien"
--- apres ---
Avant de dériver un logarithme, sépare-le : produits, quotients et puissances deviennent des sommes, et chaque terme se dérive en une ligne.
:::

:::pont ref=K31 kp=MATH-103.C4:logarithme domaine=finance titre="La croissance d'un produit"
$\dfrac{f'}{f}$ est la dérivée de $\ln f$. C'est aussi un **taux de croissance** : la variation, rapportée à la taille.
--- apres ---
Un produit de deux quantités : leurs croissances s'ajoutent. Un quotient : elles se retranchent. C'est ainsi que l'on décompose de tête la croissance d'un chiffre d'affaires.
:::

:::classer ref=K32 kp=MATH-103.C4:choisir figure=arbre-des-regles titre="Quelle règle en premier ?"
Une seule question : quelle est la dernière opération ?
:::

:::estompe ref=K33 kp=MATH-103.C4:choisir montrer=0 titre="Deux règles emboîtées"
Dehors, un produit. Dedans, une composée. On commence par préparer la pièce la plus petite.
--- etape but="La pièce intérieure" ---
$\left(e^{-x^2}\right)' = -2xe^{-x^2}$.
--- etape but="Le produit" ---
$1 \times e^{-x^2} + x \times (-2x)e^{-x^2} = (1 - 2x^2)e^{-x^2}$.
--- etape but="Un point, pour contrôler" ---
$f'(1) = -e^{-1} \approx -0{,}37$. Un taux d'accroissement en $1$ donne presque la même chose.
:::

:::pont ref=K34 kp=MATH-103.C4:exponentielle domaine=ia titre="Un neurone qui hésite apprend mieux"
Un réseau de neurones se corrige en suivant des dérivées, couche après couche, avec la règle de la composée.
--- apres ---
Prochain écran, un programme contrôle la pente de $x^3$ en $2$. Trois élèves ont répondu. Le taux affiché sera très proche de la bonne pente.
:::

:::python kp=MATH-103.C4:choisir titre="Un correcteur en quelques lignes"
```python
montee = 2.001**3 - 2**3
taux = montee / 0.001
for pente in [6, 12, 24]:
    if abs(taux - pente) < 0.1:
        print("accord", pente)
```
```sortie
accord 12
```
:::

:::carte ref=K35 kp=MATH-103.C4:choisir titre="Presque pareil : bon ou mauvais signe ?"
Contrôle toujours une dérivée en un point. Encore faut-il savoir lire l'écart.
:::

:::recap refs=P4,K19 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-103.C4:composee titre="Le carré dedans, le carré dehors"
Tu ne connais pas $f$. Deux nombres suffisent pourtant.
:::

:::carte ref=K37 kp=MATH-103.C4:composee titre="Le ballon"
Les cent centimètres cubes par seconde sont constants. Le rayon, lui, grandit-il toujours aussi vite ?
:::

:::carte ref=K38 kp=MATH-103.C4:exponentielle confiance=oui titre="Une puissance qui bouge deux fois"
$x^x$ : la variable est aux deux étages.
:::

:::carte ref=K39 kp=MATH-103.C4:composee titre="Le chemin du retour"
On ne te demande pas la formule de $g$. Personne ne l'écrit simplement.
:::

:::carte ref=K40 kp=MATH-103.C4:choisir titre="Cent dérivations"
Fais-en deux ou trois à la main. Puis arrête-toi et regarde.
:::
