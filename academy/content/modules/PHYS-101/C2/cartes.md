## Puissances de dix et notation scientifique {#S1}

:::mission ref=K01 kp=PHYS-101.C2:produit-quotient retour=S2 titre="De l'unité astronomique à l'année-lumière"
L'unité astronomique, environ la distance de la Terre au Soleil, sert à mesurer le système solaire. L'année-lumière, distance parcourue par la lumière en un an, sert à mesurer la distance des étoiles. Estime, et indique ta confiance : tu feras le calcul exact à la fin de la section sur les produits et les quotients.
--- apres ---
$1$ al $\approx 9{,}461 \times 10^{15}$ m et $1$ ua $\approx 1{,}496 \times 10^{11}$ m. Le quotient vaut $\dfrac{9{,}461}{1{,}496} \times 10^{15 - 11} \approx 6{,}32 \times 10^{4}$ : environ $63\,000$ ua dans une année-lumière. La lumière met environ $8$ minutes pour parcourir $1$ ua, et il y a environ $63\,000$ fois $8$ minutes dans une année.
:::

:::predire ref=K02 kp=PHYS-101.C2:ecriture confiance=oui titre="Douze chiffres"
L'unité astronomique vaut exactement $149\,597\,870\,700$ m, un nombre de douze chiffres. Prédis l'exposant de dix quand on l'écrit en notation scientifique.
--- apres ---
On place la virgule juste après le premier chiffre : $1{,}495\,978\,707$. Elle s'est déplacée de $11$ rangs, donc $1$ ua $= 1{,}495\,978\,707 \times 10^{11}$ m. Pour un nombre plus grand que $1$, l'exposant vaut le nombre de chiffres de la partie entière, moins un.
:::

:::carte kp=PHYS-101.C2:ecriture lire=def-notation-scientifique titre="Mantisse et exposant"
En notation scientifique, $x = a \times 10^n$ avec $1 \leq a < 10$ : la mantisse $a$ porte les chiffres, l'exposant $n$ porte la taille. Cette écriture est unique. Tu l'as vue en MATH-101 ; ici, elle sert à mesurer l'espace.
:::

:::exemple kp=PHYS-101.C2:ecriture ref=K03 pourquoi_apres=3 titre="La Lune en mètres, résolu"
Écris en mètres, en notation scientifique, le demi-grand axe de l'orbite de la Lune, $384\,400$ km.
--- etape but="Convertir" ---
$1$ km $= 10^{3}$ m, donc $384\,400$ km $= 384\,400 \times 10^{3}$ m.
--- etape but="Écrire la mantisse" ---
$384\,400 = 3{,}844 \times 10^{5}$ : la virgule se décale de $5$ rangs.
--- etape but="Regrouper" ---
$3{,}844 \times 10^{5} \times 10^{3} = 3{,}844 \times 10^{8}$ m.
:::

:::estompe ref=K04 kp=PHYS-101.C2:ecriture montrer=1 titre="À toi, avec de l'aide"
Même méthode pour le rayon équatorial nominal de Jupiter, $71\,492$ km. La conversion est faite ; termine.
--- etape but="Convertir" ---
$71\,492$ km $= 71\,492 \times 10^{3}$ m.
--- etape but="Écrire la mantisse" ---
$71\,492 = 7{,}1492 \times 10^{4}$.
--- etape but="Regrouper" ---
$7{,}1492 \times 10^{4} \times 10^{3} = 7{,}1492 \times 10^{7}$ m.
:::

:::carte ref=K05 kp=PHYS-101.C2:ecriture titre="À toi, sans aide"
Sans aide : place la virgule après le premier chiffre, puis compte les rangs.
:::

:::piege ref=K06 kp=PHYS-101.C2:ecriture confiance=oui titre="Un nombre plus petit que 1"
--- apres ---
On décale la virgule de $4$ rangs vers la droite pour obtenir $7{,}27$ : on a multiplié par $10^{4}$. Pour revenir au nombre de départ, il faut $10^{-4}$. Compter les trois zéros après la virgule donne $-3$ : c'est un rang de trop peu.
:::

:::piege ref=K07 kp=PHYS-101.C2:ecriture confiance=oui titre="Une mantisse trop grande"
--- apres ---
$45 = 4{,}5 \times 10^{1}$, donc $45 \times 10^{6} = 4{,}5 \times 10^{7}$. Quand la mantisse est divisée par $10$, l'exposant augmente de $1$ : le produit ne change pas.
:::

:::memo ref=K08 kp=PHYS-101.C2:ecriture titre="À retenir : la mantisse"
:::

:::recap refs=K05,P1 titre="Sans regarder"
:::

## Calculer en notation scientifique {#S2}

:::predire ref=K09 kp=PHYS-101.C2:produit-quotient confiance=oui titre="Deux grands nombres"
Prédis le produit sans calculatrice.
--- apres ---
On multiplie les mantisses entre elles, $2 \times 3 = 6$, et les puissances de dix entre elles, $10^{8} \times 10^{7} = 10^{15}$. Résultat : $6 \times 10^{15}$. Écrit en entier, c'est un $6$ suivi de quinze zéros.
:::

:::carte kp=PHYS-101.C2:produit-quotient lire=prop-produit-scientifique titre="Mantisses d'un côté, exposants de l'autre"
Pour multiplier, on multiplie les mantisses et on additionne les exposants : $(a \times 10^m)(b \times 10^n) = (a b) \times 10^{m + n}$. Pour diviser, on divise les mantisses et on soustrait les exposants : $\dfrac{a}{b} \times 10^{m - n}$.
:::

:::exemple kp=PHYS-101.C2:produit-quotient ref=K10 pourquoi_apres=3 titre="L'année-lumière, résolu"
L'année-lumière est la distance parcourue par la lumière dans le vide en une année julienne, $31\,557\,600$ s, à $c = 299\,792\,458$ m/s.
--- etape but="Écrire les deux nombres" ---
$c = 2{,}997\,924\,58 \times 10^{8}$ m/s et $t = 3{,}155\,76 \times 10^{7}$ s.
--- etape but="Multiplier les mantisses" ---
$2{,}997\,924\,58 \times 3{,}155\,76 \approx 9{,}4607$.
--- etape but="Additionner les exposants" ---
$8 + 7 = 15$, donc $1$ al $\approx 9{,}461 \times 10^{15}$ m.
:::

:::carte kp=PHYS-101.C2:renormaliser titre="Renormaliser"
Le produit de deux mantisses est entre $1$ et $100$. S'il dépasse $10$, on décale la virgule d'un rang et on ajoute $1$ à l'exposant : $12 \times 10^{12} = 1{,}2 \times 10^{13}$. Un quotient de mantisses peut tomber sous $1$ : $0{,}5 \times 10^{3} = 5 \times 10^{2}$.
:::

:::serie ref=K11 kp=PHYS-101.C2:renormaliser sinon=rappel-renormaliser titre="Trois renormalisations"
Un test rapide : remets chaque mantisse entre $1$ et $10$.
:::

:::carte id=rappel-renormaliser kp=PHYS-101.C2:renormaliser titre="Rappel : la mantisse et l'exposant se compensent"
Le produit $a \times 10^n$ ne doit pas changer. Si tu divises la mantisse par $10$, multiplie la puissance de dix par $10$ : l'exposant augmente de $1$. Exemple : $35 \times 10^{-6} = 3{,}5 \times 10^{1} \times 10^{-6} = 3{,}5 \times 10^{-5}$.
:::

:::estompe ref=K12 kp=PHYS-101.C2:produit-quotient montrer=1 titre="À toi, avec de l'aide"
Un quotient cette fois : la durée que met la lumière pour parcourir une unité astronomique. Le quotient est posé ; termine.
--- etape but="Poser le quotient" ---
$t = \dfrac{1{,}495\,978\,707 \times 10^{11}}{2{,}997\,924\,58 \times 10^{8}}$.
--- etape but="Diviser les mantisses" ---
$\dfrac{1{,}495\,978\,707}{2{,}997\,924\,58} \approx 0{,}499$.
--- etape but="Soustraire les exposants et renormaliser" ---
$11 - 8 = 3$, puis $0{,}499 \times 10^{3} = 4{,}99 \times 10^{2}$ s, soit environ $499$ s.
:::

:::carte ref=K13 kp=PHYS-101.C2:renormaliser titre="À toi, sans aide"
Sans aide : multiplie, additionne, puis vérifie la mantisse.
:::

:::python kp=PHYS-101.C2:produit-quotient
```python
print(3e8 * 2e3)
```
```sortie
600000000000.0
```
--- apres ---
Python lit `3e8` comme $3 \times 10^{8}$ et `2e3` comme $2 \times 10^{3}$. Le produit vaut $6 \times 10^{11}$ ; Python l'affiche en entier, suivi de `.0` parce que c'est un nombre à virgule. Pour l'écrire en notation scientifique, le format `f"{x:.2e}"` donne `6.00e+11`.
:::

:::pont ref=K14 kp=PHYS-101.C2:produit-quotient domaine=info titre="La lettre e en Python"
Python, comme la plupart des langages, écrit la notation scientifique avec la lettre `e`. Les champs de réponse de ce cours ne lisent pas cette écriture : quand une question porte sur la notation scientifique, elle te demande la mantisse et l'exposant séparément.
--- apres ---
`2.5e-3` vaut $2{,}5 \times 10^{-3} = 0{,}0025$. La lettre `e` sépare la mantisse de l'exposant ; le signe moins appartient à l'exposant.
:::

:::piege ref=K15 kp=PHYS-101.C2:produit-quotient confiance=oui titre="Additionner ou multiplier ?"
--- apres ---
$10^{8} \times 10^{7}$, c'est huit facteurs $10$ suivis de sept autres : quinze facteurs en tout, donc $10^{15}$. Multiplier les exposants donnerait $10^{56}$, un nombre absurde ici.
:::

:::memo ref=K16 kp=PHYS-101.C2:produit-quotient titre="À retenir : le quotient"
:::

:::recap refs=K13,P2 titre="Sans regarder"
:::

## Ordre de grandeur {#S3}

:::predire ref=K17 kp=PHYS-101.C2:ordre-grandeur confiance=oui titre="Le rayon de Jupiter"
Pour comparer vite des tailles très différentes, on ne garde qu'une puissance de dix. Prédis laquelle convient au rayon de Jupiter.
--- apres ---
$7{,}1492 \times 10^{7}$ m vaut $7{,}1$ fois $10^{7}$ m, mais seulement $1{,}4$ fois moins que $10^{8}$ m. En rapport, $10^{8}$ m est la puissance de dix la plus proche : c'est l'ordre de grandeur.
:::

:::carte kp=PHYS-101.C2:ordre-grandeur lire=def-ordre-grandeur figure=ordre-grandeur titre="La puissance de dix la plus proche"
L'ordre de grandeur de $a \times 10^n$ est la puissance de dix la plus proche en rapport : $10^n$ si $a < \sqrt{10} \approx 3{,}16$, $10^{n + 1}$ sinon. Sur une échelle logarithmique, $\sqrt{10}$ est exactement à mi-chemin entre $1$ et $10$.
:::

:::exemple kp=PHYS-101.C2:ordre-grandeur ref=K18 pourquoi_apres=2 titre="Pourquoi le seuil est racine de dix"
On compare les deux rapports, chacun supérieur ou égal à $1$.
--- etape but="Deux rapports" ---
$\dfrac{a \times 10^n}{10^n} = a$ et $\dfrac{10^{n + 1}}{a \times 10^n} = \dfrac{10}{a}$.
--- etape but="Comparer" ---
$10^n$ est la plus proche quand $a < \dfrac{10}{a}$, c'est-à-dire, en multipliant par $a$, quand $a^2 < 10$.
--- etape but="Conclure" ---
$a$ est positif, donc $a^2 < 10$ équivaut à $a < \sqrt{10} \approx 3{,}16$.
:::

:::carte kp=PHYS-101.C2:ordre-grandeur titre="Une autre règle"
On rencontre aussi une règle qui compare la mantisse à $5$. Les deux ne diffèrent que pour $3{,}16 \leq a < 5$ : la distance Terre-Lune, $3{,}844 \times 10^{8}$ m, donne $10^{9}$ m avec $\sqrt{10}$, et $10^{8}$ m avec $5$. Ce cours suit $\sqrt{10}$, et ses questions évitent cette zone.
:::

:::classer ref=K19 kp=PHYS-101.C2:ordre-grandeur figure=echelle-distances titre="Trois longueurs de l'espace"
Pour chaque longueur, choisis son ordre de grandeur.
:::

:::estompe ref=K20 kp=PHYS-101.C2:ordre-grandeur montrer=1 parties=b titre="À toi, avec de l'aide"
L'ordre de grandeur de l'année-lumière. La notation scientifique est écrite ; termine.
--- etape but="Écrire en notation scientifique" ---
$9\,460\,730\,472\,580\,800$ m $\approx 9{,}461 \times 10^{15}$ m.
--- etape but="Comparer la mantisse à racine de dix" ---
$9{,}461 > 3{,}16$ : l'ordre de grandeur est la puissance du dessus, $10^{16}$ m.
:::

:::carte ref=K21 kp=PHYS-101.C2:ordre-grandeur titre="À toi, sans aide"
Sans aide : regarde la mantisse avant l'exposant.
:::

:::piege ref=K22 kp=PHYS-101.C2:ordre-grandeur confiance=oui titre="Un exposant négatif"
--- apres ---
La mantisse $7{,}27$ dépasse $\sqrt{10}$ : on monte d'une puissance de dix. Au-dessus de $10^{-4}$, il y a $10^{-3}$, qui est dix fois plus grand. L'ordre de grandeur est donc $10^{-3}$.
:::

:::pont ref=K23 kp=PHYS-101.C2:ordre-grandeur domaine=finance titre="Des rendements en points de base"
En finance, les petits taux se comptent en points de base : un point de base vaut $10^{-4}$, soit $0{,}01\,\%$. Les données viennent des cours de clôture ajustés du fonds indiciel SPY en 2025.
--- apres ---
$0{,}0727\,\% = 7{,}27 \times 10^{-4}$ : $7{,}27$ points de base par jour en moyenne, d'ordre de grandeur $10^{-3}$. Confondre $0{,}0727$ et $0{,}0727\,\%$ revient à se tromper d'un facteur $100$. Ces chiffres décrivent 2025 ; ils ne disent rien des rendements futurs.
:::

:::pont ref=K24 kp=PHYS-101.C2:ordre-grandeur domaine=maths titre="Racine de dix et exposant un demi"
En MATH-101, tu as vu que $10^{1/2} = \sqrt{10}$. Sur une échelle logarithmique, on lit les exposants.
--- apres ---
Le milieu des exposants $8$ et $9$ est $8{,}5$, et $10^{8{,}5} = \sqrt{10} \times 10^{8} \approx 3{,}16 \times 10^{8}$. C'est pour cela que ce cours prend $\sqrt{10}$ comme seuil de l'ordre de grandeur ; une autre convention, plus simple mais moins justifiée, prend $5$.
:::

:::memo ref=K25 kp=PHYS-101.C2:ordre-grandeur titre="À retenir : l'ordre de grandeur"
:::

:::recap refs=K21,P3 titre="Sans regarder"
:::

## Chiffres significatifs {#S4}

:::predire ref=K26 kp=PHYS-101.C2:chiffres-significatifs confiance=oui titre="Combien de chiffres comptent ?"
Écrire $6{,}957 \times 10^{8}$ m plutôt que $7 \times 10^{8}$ m, c'est dire qu'on connaît la valeur à quatre chiffres près. Prédis combien de chiffres comptent dans un petit nombre.
--- apres ---
On part du premier chiffre non nul, le $2$. Les zéros de tête ne font que placer la virgule ; le zéro final dit que la valeur est connue à ce rang. $0{,}002\,50 = 2{,}50 \times 10^{-3}$ : trois chiffres significatifs.
:::

:::carte kp=PHYS-101.C2:chiffres-significatifs lire=def-chiffres-significatifs titre="Où commencer à compter"
Les chiffres significatifs commencent au premier chiffre non nul. Les zéros de tête ne comptent pas ; les zéros qui suivent un chiffre non nul comptent. En notation scientifique, ce sont les chiffres de la mantisse.
:::

:::serie ref=K27 kp=PHYS-101.C2:chiffres-significatifs sinon=rappel-chiffres titre="Trois comptes"
Un test rapide : compte les chiffres significatifs.
:::

:::carte id=rappel-chiffres kp=PHYS-101.C2:chiffres-significatifs titre="Rappel : compter les chiffres significatifs"
Pars du premier chiffre non nul et compte tout ce qui suit, zéros compris. $0{,}0400$ : on part du $4$, puis deux zéros, donc trois chiffres. En notation scientifique, l'exposant ne compte jamais : seule la mantisse compte.
:::

:::carte kp=PHYS-101.C2:chiffres-significatifs titre="Arrondir un résultat"
Un produit ou un quotient garde autant de chiffres significatifs que la donnée mesurée qui en a le moins. Les valeurs exactes ne comptent pas : $c = 299\,792\,458$ m/s, les $86\,400$ s d'un jour, le $2$ d'un aller-retour. On n'arrondit qu'à la fin du calcul.
:::

:::exemple kp=PHYS-101.C2:chiffres-significatifs ref=K28 pourquoi_apres=2 titre="Un aller-retour mesuré, résolu"
Exemple fictif. Un signal lumineux revient d'un réflecteur après $2{,}6$ s. À quelle distance est le réflecteur ?
--- etape but="Calculer" ---
L'aller-retour fait deux fois la distance : $d = \dfrac{299\,792\,458 \times 2{,}6}{2} \approx 389\,730\,195$ m.
--- etape but="Compter" ---
$2{,}6$ s, mesurée, a deux chiffres significatifs ; $c$ et le $2$ sont exacts.
--- etape but="Arrondir" ---
$d \approx 3{,}9 \times 10^{8}$ m. Écrire $389\,730\,195$ m prétendrait connaître la distance au mètre près.
:::

:::estompe ref=K29 kp=PHYS-101.C2:chiffres-significatifs montrer=1 titre="À toi, avec de l'aide"
Même méthode, pour un aller simple de $1{,}28$ s. Le calcul est fait ; termine.
--- etape but="Calculer" ---
$d = 299\,792\,458 \times 1{,}28 \approx 383\,734\,346$ m.
--- etape but="Compter" ---
$1{,}28$ s a trois chiffres significatifs ; $c$ est exacte.
--- etape but="Arrondir" ---
$d \approx 3{,}84 \times 10^{8}$ m.
:::

:::carte ref=K30 kp=PHYS-101.C2:chiffres-significatifs titre="À toi, sans aide"
Sans aide : calcule la distance, compte les chiffres significatifs de la durée, puis arrondis.
:::

:::piege ref=K31 kp=PHYS-101.C2:chiffres-significatifs confiance=oui titre="Neuf chiffres exacts"
--- apres ---
La vitesse de la lumière a neuf chiffres, mais elle est exacte : elle n'apporte aucune incertitude. La durée $3{,}0$ s, mesurée, en a deux. Le résultat en garde deux : $9{,}0 \times 10^{8}$ m.
:::

:::memo ref=K32 kp=PHYS-101.C2:chiffres-significatifs titre="À retenir : les zéros"
:::

:::recap refs=K30,P4 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::classer ref=K33 kp=PHYS-101.C2:ordre-grandeur titre="Quel outil ?"
Pour chaque besoin, choisis l'outil du chapitre.
:::

:::recap refs=K05,K13,K21,K30 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée du chapitre : écrire, calculer, ordre de grandeur, chiffres significatifs.
:::
