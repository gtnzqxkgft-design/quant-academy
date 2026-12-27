## La question à l'envers {#S1}

:::mission ref=K01 kp=MATH-102.C5:doublement retour=S5 titre="Livret A : quand ton argent aura-t-il doublé ?"
Tu sais calculer ce que devient un capital après $n$ années. Ici, on demande l'inverse : combien d'années ? Choisis une réponse et dis si tu en es sûr. À la fin du chapitre, il te faudra dix secondes.
--- apres ---
De tête, $\dfrac{72}{1{,}7} \approx 42$ ans ; le calcul exact donne $41{,}1$ ans. Deux réserves : ce taux est fixé par l'État et changera, et les prix montent aussi pendant ce temps. Doubler ses euros n'est pas doubler ce qu'ils achètent.
:::

:::manipuler modele=fonction famille=logarithme k=1 niveau=2 x=0.1 x_min=0.1 x_max=10 x_pas=0.1 y_min=-3 y_max=3 masquer=antecedent ref=K02 kp=MATH-102.C5:definition-ln titre="L'exposant caché"
$\ln(x)$ est l'exposant à donner à $e$ pour obtenir $x$. Avance $x$ jusqu'à ce que la courbe atteigne la hauteur $2$. En chemin, lis sa hauteur en $x = 1$.
--- apres ---
$e^2 \approx 7{,}4$. La courbe monte de moins en moins vite : pour gagner $1$ de plus en hauteur, il faut multiplier $x$ par $e$. Et elle passe par zéro en $x = 1$, car $e^0 = 1$.
:::

:::carte ref=K03 kp=MATH-102.C5:definition-ln lire=def-ln titre="Le logarithme défait l'exponentielle"
Pour $x > 0$, $\ln(x)$ est **l'exposant qu'il faut donner à** $e$ **pour obtenir** $x$ :
$$y = \ln(x) \quad \text{veut dire} \quad e^y = x.$$
C'est la fonction réciproque de $e^x$, comme la racine carrée pour le carré. On garde la valeur exacte $\ln(\dots)$ jusqu'à la dernière ligne.
:::

:::serie ref=K04 kp=MATH-102.C5:definition-ln titre="Faire et défaire"
Une fonction, puis sa réciproque : on revient au point de départ.
:::

:::piege ref=K05 kp=MATH-102.C5:definition-ln confiance=oui titre="Le logarithme d'un petit nombre"
--- apres ---
$\ln(x)$ existe pour $x > 0$ seulement, car $e^y$ est toujours positif. Mais **son résultat** peut être négatif : c'est le cas dès que $x$ est plus petit que $1$. Une baisse de prix aura un logarithme négatif.
:::

:::carte ref=K06 kp=MATH-102.C5:definition-ln figure=exp-et-ln lire=prop-reciproque titre="Deux courbes en miroir"
Échanger l'entrée et la sortie, c'est échanger les deux coordonnées. La courbe de $\ln$ est donc le reflet de celle de $e^x$ dans la droite $y = x$. L'une grimpe très vite, l'autre très lentement.
:::

:::pont ref=K07 kp=MATH-102.C5:definition-ln domaine=ia titre="Punir un modèle trop sûr de lui"
Un modèle de langage devine le mot suivant et donne une probabilité à chaque mot. On regarde celle qu'il avait donnée au vrai mot, puis on calcule sa pénalité.
--- apres ---
Donner une probabilité presque nulle à ce qui arrive coûte très cher : $-\ln(0{,}001) \approx 6{,}9$. Tout l'apprentissage de ces modèles consiste à faire baisser cette pénalité.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## Les produits deviennent des sommes {#S2}

:::predire ref=K09 kp=MATH-102.C5:proprietes confiance=oui titre="De 2 et 3 vers 6"
Rappelle-toi ce qu'est un logarithme : un exposant.
--- apres ---
Multiplier des puissances de $e$ additionne les exposants. Le logarithme fait donc la même chose : il transforme un produit en somme. C'est pour cela qu'il a été inventé.
:::

:::estompe ref=K10 kp=MATH-102.C5:proprietes montrer=1 titre="Trois règles en une seule idée"
**L'idée** : remplacer chaque nombre par une puissance de $e$, puis lire l'exposant.
--- etape but="Passer aux puissances de e" ---
$a = e^x$ et $b = e^y$ : c'est la définition de $x = \ln(a)$ et $y = \ln(b)$.
--- etape but="Produit" ---
$ab = e^{x+y}$, donc $\ln(ab) = \ln(a) + \ln(b)$.
--- etape but="Quotient" ---
$\dfrac{a}{b} = e^{x-y}$, donc $\ln\left(\dfrac{a}{b}\right) = \ln(a) - \ln(b)$.
--- etape but="Puissance" ---
$a^n = e^{nx}$, donc $\ln(a^n) = n\ln(a)$.
:::

:::carte ref=K11 kp=MATH-102.C5:proprietes lire=prop-produit titre="Produit, quotient, puissance"
Pour $a$ et $b$ strictement positifs :
$$\ln(ab) = \ln(a) + \ln(b)$$
$$\ln\left(\dfrac{a}{b}\right) = \ln(a) - \ln(b)$$
$$\ln(a^n) = n\ln(a)$$
Un produit devient une somme, un exposant devient un facteur. C'est cette dernière règle qui fera descendre les inconnues cachées en exposant.
:::

:::piege ref=K12 kp=MATH-102.C5:proprietes confiance=oui titre="Deux logarithmes qui s'ajoutent"
--- apres ---
$\ln(a + b)$ n'a aucune règle : on le laisse tel quel. En cas de doute, teste avec $a = b = 1$ : $\ln(2)$ n'est pas $0 + 0$.
:::

:::exemple kp=MATH-102.C5:proprietes ref=K13 pourquoi_apres=2 titre="Ouvrir un logarithme, résolu"
Pour $x > 0$, écris $\ln(3x^2)$ avec $\ln(3)$ et $\ln(x)$.
--- etape but="Repérer la dernière opération" ---
$3x^2 = 3 \times x^2$ : c'est un produit, donc $\ln(3x^2) = \ln(3) + \ln(x^2)$.
--- etape but="Faire descendre l'exposant" ---
$\ln(x^2) = 2\ln(x)$, donc $\ln(3x^2) = \ln(3) + 2\ln(x)$.
--- etape but="Contrôler avec un nombre" ---
Pour $x = 2$ : $\ln(12) \approx 2{,}485$ et $1{,}099 + 2 \times 0{,}693 \approx 2{,}485$.
:::

:::carte ref=K14 kp=MATH-102.C5:proprietes titre="À toi, sans aide : refermer un logarithme"
Dans l'autre sens : plusieurs logarithmes, un seul résultat. Commence par le facteur placé devant.
:::

:::classer ref=K15 kp=MATH-102.C5:proprietes titre="Diviser deux logarithmes, ou les soustraire ?"
Trois calculs qui se ressemblent, trois résultats différents.
:::

:::carte ref=K08 kp=MATH-102.C5:proprietes lire=def-log titre="Compter les zéros"
Le **logarithme décimal** $\log(x)$ est l'exposant de $10$ qui donne $x$ : $\log(1\,000) = 3$. Il compte les zéros. Pour passer de l'un à l'autre :
$$\ln(x) = \ln(10) \times \log(x).$$
Et $\ln(10)$ vaut environ $2{,}3$. Attention : en Python et en finance, `log` désigne souvent $\ln$.
:::

:::pont ref=K16 kp=MATH-102.C5:proprietes domaine=info titre="Quand un ordinateur affiche zéro"
Pour juger un modèle sur $200$ jours, on multiplie la probabilité qu'il donnait à chaque journée. Un ordinateur ne sait pas écrire un nombre aussi petit que $0{,}01^{200}$.
--- apres ---
$200 \times \ln(0{,}01) \approx -921$ : la somme tient sans peine. Le modèle dont la somme est la plus haute est le meilleur. Tu retrouveras cette idée en statistique, puis dans tous les modèles d'apprentissage.
:::

:::recap refs=P2,K07 kp=MATH-102.C5:proprietes titre="Sans regarder"
:::

## Combien de temps ? {#S3}

:::manipuler modele=fonction famille=exponentielle u0=100 taux=0.05 niveau=200 x=3 x_min=0 x_max=30 x_pas=1 nom_x=années nom_y=valeur unite_y=€ masquer=antecedent confiance=oui ref=K17 kp=MATH-102.C5:doublement titre="Quelle année dépasse le double ?"
Avant de toucher au curseur, parie sur une durée. Avance ensuite année par année, jusqu'à passer la ligne des $200$ €.
--- apres ---
Avec des intérêts simples, il faudrait $20$ ans : les intérêts sur les intérêts font gagner cinq ans. Chercher à tâtons marche, mais une formule ira plus vite.
:::

:::estompe ref=K18 kp=MATH-102.C5:doublement montrer=1 titre="Le temps de doublement, démontré"
**L'idée** : l'inconnue est coincée en exposant. Le logarithme la fait descendre.
--- etape but="Poser l'équation" ---
On cherche $n$ tel que $(1 + r)^n = 2$. La somme de départ a disparu : elle ne compte pas.
--- etape but="Faire descendre l'exposant" ---
$n\ln(1 + r) = \ln(2)$.
--- etape but="Isoler" ---
$n = \dfrac{\ln(2)}{\ln(1 + r)}$.
:::

:::exemple kp=MATH-102.C5:equation ref=K19 pourquoi_apres=1 titre="De 2 000 à 3 000 €, résolu"
Un placement fictif rapporte $4$ % par an. En combien de temps $2\,000$ € deviennent-ils $3\,000$ € ?
--- etape but="Isoler la puissance" ---
$2\,000 \times 1{,}04^x = 3\,000$, donc $1{,}04^x = 1{,}5$.
--- etape but="Prendre le logarithme" ---
$x\ln(1{,}04) = \ln(1{,}5)$.
--- etape but="Diviser" ---
$x = \dfrac{\ln(1{,}5)}{\ln(1{,}04)} \approx 10{,}3$ ans. En général, $a^x = b$ donne $x = \dfrac{\ln(b)}{\ln(a)}$.
:::

:::estompe ref=K20 kp=MATH-102.C5:equation montrer=1 titre="Une chute de moitié, avec de l'aide"
Même méthode, mais le coefficient est plus petit que $1$. Surveille les signes.
--- etape but="Poser l'équation" ---
Perdre $8$ %, c'est multiplier par $0{,}92$. On cherche $x$ tel que $0{,}92^x = 0{,}5$.
--- etape but="Prendre le logarithme" ---
$x = \dfrac{\ln(0{,}5)}{\ln(0{,}92)} \approx 8{,}3$ : moins divisé par moins.
--- etape but="Répondre en années entières" ---
$0{,}92^8 \approx 0{,}513$, puis $0{,}92^9 \approx 0{,}472$ : la neuvième année.
:::

:::piege ref=K21 kp=MATH-102.C5:equation confiance=oui titre="Le logarithme de quoi ?"
--- apres ---
On prend le logarithme de ce qui est élevé à la puissance $x$ : le coefficient, $1 + r$. Contrôle toujours l'ordre de grandeur : un taux de $6$ % ne triple rien en un an.
:::

:::carte ref=K22 kp=MATH-102.C5:doublement lire=prop-72 titre="La règle de 72"
$$\text{temps de doublement} \approx \dfrac{72}{\text{taux en \%}}.$$
Cette règle remplace $\dfrac{\ln(2)}{\ln(1 + r)}$ sans calculatrice, à quelques mois près pour des taux de $3$ à $12$ %. Elle marche aussi pour une baisse : elle donne alors un temps de division par deux, moins précis.
:::

:::pont ref=K23 kp=MATH-102.C5:doublement domaine=physique titre="L'iode 131 à l'hôpital"
On soigne certaines maladies de la thyroïde avec de l'iode radioactif. Pour savoir quand il n'en reste presque plus, on compte en moitiés.
--- apres ---
Un doublement et une division par deux obéissent à la même équation. Un médecin et un banquier utilisent la même formule, avec $2$ ou avec $0{,}5$.
:::

:::carte ref=K25 kp=MATH-102.C5:equation titre="À toi, sans aide : quel mois ?"
Résous d'abord avec un nombre à virgule, puis réponds à la question posée.
:::

:::recap refs=P3,K22 kp=MATH-102.C5:equation titre="Sans regarder"
:::

## Le rendement logarithmique {#S4}

:::predire ref=K26 kp=MATH-102.C5:rendement-log confiance=oui titre="Remonter après une chute de moitié"
Réponds vite, puis vérifie avec $100$ €.
--- apres ---
$-50$ % et $+100$ % s'annulent : en pour cent, rien ne le laisse deviner. En logarithme, c'est évident : $-0{,}693$ et $+0{,}693$. Voilà pourquoi les quants changent d'unité.
:::

:::carte ref=K27 kp=MATH-102.C5:rendement-log lire=def-rendement-log titre="Une autre façon de mesurer un gain"
Un cours passe de $P_0$ à $P_1$. Son **rendement logarithmique** est
$$\ln\left(\dfrac{P_1}{P_0}\right).$$
On l'écrit souvent en %. Le rendement que tu connais, $\dfrac{P_1}{P_0} - 1$, s'appelle le rendement **simple**. On passe de l'un à l'autre avec $\ln$ et $e^x$.
:::

:::exemple kp=MATH-102.C5:rendement-log ref=K28 pourquoi_apres=3 titre="100, 110, puis 99 €, résolu"
Un cours fictif vaut $100$ €, puis $110$ €, puis $99$ €. Compare les deux façons d'additionner.
--- etape but="Rendements simples" ---
$+10$ %, puis $-10$ %. Leur somme est nulle, alors que le cours a baissé.
--- etape but="Rendements logarithmiques" ---
$\ln\left(\dfrac{110}{100}\right) \approx 9{,}53$ %, puis $\ln\left(\dfrac{99}{110}\right) \approx -10{,}54$ %.
--- etape but="Additionner" ---
Somme : $-1{,}01$ %. C'est exactement $\ln\left(\dfrac{99}{100}\right)$ : le $110$ a disparu.
:::

:::estompe ref=K29 kp=MATH-102.C5:rendement-log montrer=1 titre="−50 % puis +50 %, avec de l'aide"
Deux années de sens contraire, avec le même pourcentage.
--- etape but="Écrire les coefficients" ---
$0{,}5$ la première année, $1{,}5$ la seconde.
--- etape but="Additionner les logarithmes" ---
$\ln(0{,}5) + \ln(1{,}5) \approx -0{,}693 + 0{,}405 \approx -0{,}288$, soit $-28{,}8$ %.
--- etape but="Revenir au rendement simple" ---
$e^{-0{,}288} - 1 \approx -0{,}25$ : une perte de $25$ %.
:::

:::python kp=MATH-102.C5:rendement-log titre="Le total que les pourcentages cachent"
```python
import math  # math.log est ln
s = 0
for r in [0.2, -0.2]:
    s = s + math.log(1 + r)
print(round(100 * s, 1))
```
```sortie
-4.1
```
--- apres ---
$100 \times \ln(1{,}2 \times 0{,}8) = 100 \times \ln(0{,}96) \approx -4{,}1$, alors que les deux pourcentages s'annulent. Remplace la liste par $250$ séances : la boucle ne change pas, et elle donne le rendement logarithmique de l'année.
:::

:::pont ref=K30 kp=MATH-102.C5:rendement-log domaine=finance titre="L'année 2025 de la bourse américaine"
Si l'on additionne les $250$ rendements simples quotidiens de ce fonds, on trouve $18{,}17$ %. Ce n'est pas ce que l'investisseur a gagné. Les rendements logarithmiques, eux, s'additionnent sans erreur.
--- apres ---
$17{,}7$ %, et non $18{,}17$ : la somme de rendements simples n'est le rendement de rien. Calculs faits sur les cours de clôture ajustés, en dollars, du 31 décembre 2024 au 31 décembre 2025.
:::

:::carte ref=K33 kp=MATH-102.C5:petit-taux lire=prop-petit-log titre="Près de 1, le logarithme ne fait presque rien"
Tu connais $e^r \approx 1 + r$. À l'envers, pour un petit $r$ :
$$\ln(1 + r) \approx r.$$
Sur une séance ordinaire, rendement simple et rendement logarithmique se confondent. L'écart vaut environ $\dfrac{r^2}{2}$, et le logarithme est toujours le plus petit des deux.
:::

:::pont ref=K34 kp=MATH-102.C5:petit-taux domaine=finance titre="Une séance pas comme les autres"
En pleine crise financière, la bourse américaine connaît une de ses plus fortes hausses en un jour. Ce jour-là, les deux rendements ne se confondent plus.
--- apres ---
$\dfrac{0{,}1158^2}{2} \approx 0{,}0067$ : l'ordre de grandeur de l'écart, $0{,}62$ point. Un quant garde l'approximation pour les calculs de tête, jamais pour un jour de crise.
:::

:::manipuler modele=fonction famille=exponentielle u0=10 taux=0.03 taux_min=0.02 taux_max=0.12 taux_pas=0.01 echelle=log compare=exponentielle compare_u0=100 compare_taux=0.08 x_min=0 x_max=30 nom_x=années nom_y=valeur unite_y=€ nom_a="à régler" nom_b=fixe ref=K31 kp=MATH-102.C5:echelle-log titre="Deux droites parallèles"
Sur cet axe vertical, une même distance multiplie toujours par le même nombre : autant de $10$ à $100$ que de $100$ à $1\,000$. Règle le taux pour rendre les deux droites parallèles.
--- apres ---
Sur un tel axe, une croissance à taux constant est une droite. Un quant lit ainsi un graphique de long terme : la pente donne le taux, la hauteur seulement le point de départ.
:::

:::carte ref=K32 kp=MATH-102.C5:echelle-log figure=echelle-log lire=def-echelle-log titre="Même distance, même multiplication"
Sur une **échelle logarithmique**, on place chaque nombre à la hauteur de son logarithme. Une même distance ne veut plus dire « le même écart », mais « le même rapport ». Compare les deux axes de la figure.
:::

:::piege ref=K35 kp=MATH-102.C5:rendement-log confiance=oui titre="« En moyenne, zéro »"
--- apres ---
Avant de croire une moyenne de rendements, demande : simple ou logarithmique ? Seule la moyenne logarithmique, multipliée par le nombre d'années, redonne le vrai résultat.
:::

:::recap refs=P4,P5 kp=MATH-102.C5:rendement-log titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K36 kp=MATH-102.C5:doublement titre="À toi : multiplier par quatre"
Réponds en moins de dix secondes, sans papier. On n'attend pas une décimale, on attend une idée.
--- apres ---
Multiplier par $4$, c'est doubler deux fois. Avant de sortir un logarithme, regarde si le but est une puissance de $2$.
:::

:::carte ref=K37 kp=MATH-102.C5:proprietes titre="À toi : la longueur d'un très grand nombre"
Impossible de l'écrire de tête. Mais sa longueur se lit sur une puissance de $10$.
--- apres ---
$2^{100} = (2^{10})^{10} \approx 10^{30}$. Attention au dernier pas : $10^{30}$ s'écrit avec un chiffre de plus que son exposant.
:::

:::carte ref=K38 kp=MATH-102.C5:petit-taux titre="À toi : l'action qui fait du surplace"
En moyenne, cette action ne bouge pas. Et la valeur de ton portefeuille ?
--- apres ---
Regroupe ce qui se répète : un cycle multiplie par $0{,}99$. Et retiens la leçon : des secousses autour d'une moyenne nulle font perdre de l'argent.
:::

:::carte ref=K39 kp=MATH-102.C5:petit-taux titre="À toi : pourquoi 72 ?"
Tout le monde connaît la règle. Peu de gens savent d'où elle vient, et c'est ce que l'on te demande.
--- apres ---
Une formule exacte, une approximation, une correction : beaucoup de règles de tête sont nées ainsi. La bonne question est toujours : pour quels taux est-elle fiable ?
:::

:::carte ref=K24 kp=MATH-102.C5:proprietes titre="À toi : deux géants à comparer"
Un piège classique : la réponse au hasard a une chance sur deux, l'explication n'en a aucune.
--- apres ---
Changer la base de $99$ à $100$ multiplie par $e$ environ ; ajouter $1$ à l'exposant multiplie par $99$. Devant deux nombres énormes, prends leur quotient ou leurs logarithmes.
:::
