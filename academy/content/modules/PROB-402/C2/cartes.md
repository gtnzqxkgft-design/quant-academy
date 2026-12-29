## Des portes à sens unique {#S1}

:::mission ref=K01 kp=PROB-402.C2:nature retour=S6 figure=pieces titre="L'appartement piégé"
Suis les flèches depuis la pièce 1.
--- apres ---
Certains endroits ne sont que des lieux de passage. On les reconnaît au dessin des flèches, sans aucun calcul.
:::

:::predire ref=K02 kp=PROB-402.C2:acces figure=pieces titre="Revenir de la pièce 3"
Prends ton temps : marche autant que tu veux.
--- apres ---
Un état est **accessible** s'il existe un chemin de flèches, long ou court.
:::

## Où peut-on aller ? {#S2}

:::estompe ref=K03 kp=PROB-402.C2:acces montrer=0 titre="Compter les pièces"
**L'idée** : suis les flèches jusqu'à ne plus rien trouver de neuf.
--- etape but="Depuis 5" ---
Y a-t-il une sortie ?
--- etape but="Depuis 3" ---
Un aller, un retour.
--- etape but="Depuis 1" ---
Plusieurs pas sont permis.
:::

:::classer ref=K04 kp=PROB-402.C2:acces titre="Aller, et retour ?"
Teste les deux sens.
:::

:::piege ref=K06 kp=PROB-402.C2:acces confiance=oui titre="Une case qui vaut zéro"
De combien de pas parle $P$ ?
--- apres ---
Zéro en un pas, mais en deux ? Un détour par l'état 2 peut suffire.
:::

:::recap refs=P1,K05/1 kp=PROB-402.C2:acces titre="Deux comptages"
:::

## Les groupes {#S3}

:::predire ref=K07 kp=PROB-402.C2:classes figure=pieces titre="Combien de groupes ?"
Deux pièces du même groupe : aller et retour possibles.
--- apres ---
Ces groupes sont les **classes**. Chaque état est dans une seule classe.
:::

:::carte ref=K08 kp=PROB-402.C2:classes lire=def-classe titre="La classe de l'état 1"
Dessine les cinq flèches d'abord.
:::

:::estompe ref=K09 kp=PROB-402.C2:classes montrer=0 titre="Du tableau aux classes"
**L'idée** : une case non nulle, une flèche.
--- etape but="La classe de 1" ---
Peut-on quitter 1 et 2 ?
--- etape but="Toutes les classes" ---
Cherche les allers-retours.
--- etape but="Les classes fermées" ---
Une classe sans sortie.
:::

:::carte ref=K10 kp=PROB-402.C2:classes figure=ronde titre="Une ronde"
Peut-on aller de n'importe où à n'importe où ?
:::

:::piege ref=K11 kp=PROB-402.C2:classes confiance=oui titre="Et les cases nulles ?"
Repense à la ronde.
--- apres ---
Combien de cases nulles dans la ronde ? Six. Et pourtant, on va partout.
:::

:::recap refs=P2,K12/1 kp=PROB-402.C2:classes titre="Compter les classes"
:::

## Revenir, ou pas {#S4}

:::predire ref=K13 kp=PROB-402.C2:nature titre="La porte sans retour"
Une petite chance, mais répétée sans fin.
--- apres ---
**Transitoire** : on finit par quitter l'état pour toujours. **Récurrent** : on y revient toujours.
:::

:::estompe ref=K14 kp=PROB-402.C2:nature montrer=0 titre="Compter les visites"
**L'idée** : à chaque départ, la même chance de revenir.
--- etape but="Deux retours" ---
Deux réussites de suite.
--- etape but="Aucun retour" ---
Le contraire de revenir.
--- etape but="La moyenne" ---
Une somme géométrique.
:::

:::classer ref=K15 kp=PROB-402.C2:nature titre="Trois pièces, trois natures"
Peut-on partir pour toujours ?
:::

:::piege ref=K16 kp=PROB-402.C2:nature confiance=oui titre="Quitter n'est pas disparaître"
Une fois en 4, où vas-tu ?
--- apres ---
Partir, est-ce forcément partir pour toujours ? Non. C'est le retour garanti qui rend un état récurrent.
:::

:::manipuler ref=K31 kp=PROB-402.C2:nature modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 niveau=10 y_min=0 y_max=90 nom_x="tours" nom_y="encore là" lettre=t sans=formule masquer=antecedent titre="Le groupe se vide"
Avance d'un tour à la fois.
:::

:::carte ref=K18 kp=PROB-402.C2:nature lire=prop-fini titre="Tous de passage ?"
Imagine un milliard de pas.
:::

:::recap refs=P3,K17/1 kp=PROB-402.C2:nature titre="Deux moyennes de visites"
:::

## Le rythme d'une chaîne {#S5}

:::predire ref=K20 kp=PROB-402.C2:periode titre="Sept pas plus tard"
Gauche, droite, gauche…
--- apres ---
Certaines chaînes ont un rythme : on ne revient qu'à des moments précis.
:::

:::exemple ref=K22/1 kp=PROB-402.C2:periode pourquoi_apres=1 titre="Deux boucles, une période"
Deux boucles ramènent au départ, en 6 et en 8 pas. Quelle est la période ?
--- etape but="Écrire des retours possibles" ---
6, 8, 12, 14, 16…
--- etape but="Chercher ce qui les divise tous" ---
2 les divise tous. 4 ne divise pas 6.
--- etape but="Conclure" ---
La période est 2.
:::

:::estompe ref=K21 kp=PROB-402.C2:periode montrer=0 figure=ronde titre="La période d'une ronde"
**L'idée** : on note les durées de retour.
--- etape but="Le premier retour" ---
Compte tous les pas.
--- etape but="La période" ---
Qu'ont en commun ces durées ?
--- etape but="Une flèche de plus" ---
Un retour très court devient possible.
:::

:::piege ref=K23 kp=PROB-402.C2:periode confiance=oui titre="Deux pas, ou trois"
Écris les durées de retour possibles.
--- apres ---
Quel nombre divise 2 **et** 3 ? Seulement 1. La chaîne n'a plus de rythme imposé.
:::

:::carte ref=K24 kp=PROB-402.C2:periode lire=def-periode titre="Une chaîne qui balance"
Compare un pas pair et un pas impair.
:::

:::recap refs=P4,K25/1 kp=PROB-402.C2:periode titre="Deux périodes"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=PROB-402.C2:nature titre="À très long terme"
Que devient un état transitoire ?
:::

:::carte ref=K27/1 kp=PROB-402.C2:nature titre="Le temps passé dans un état"
Rester compte autant que revenir.
:::

:::carte ref=K28 kp=PROB-402.C2:periode titre="Le cavalier"
Regarde seulement la couleur des cases.
:::

:::carte ref=K29 kp=PROB-402.C2:nature titre="Deux pièges sans sortie"
Où sera la chaîne dans mille ans ?
:::

:::carte ref=K30/1 kp=PROB-402.C2:nature titre="Le dernier retour"
Compte les réussites, puis l'échec.
:::

:::recap refs=K17/2,K27/2 kp=PROB-402.C2:nature titre="Deux derniers calculs"
:::
