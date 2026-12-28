## Faut-il jeter les vieux serveurs ? {#S1}

:::mission ref=K01 kp=PROB-201.C3:sans-memoire retour=S7 titre="36 000 € pour dormir tranquille"
Une petite plateforme d'échange. L'acheteur, prudent, veut tout changer : « Trois ans déjà, ils vont lâcher. » La responsable technique hésite et te demande un chiffre.
--- apres ---
Un serveur qui ne s'use pas n'a pas d'âge : $18{,}1$ % de risque dans l'année, vieux ou neuf. Avec de l'usure, tout change : pour une vie uniforme entre $0$ et $10$ ans, $10$ % la première année, $14$ % après trois ans. Avant de payer, demande donc de quoi ils meurent.
:::

:::classer ref=K02 kp=PROB-201.C3:choisir figure=quatre-formes titre="Quatre enregistrements, quatre silhouettes"
La plateforme mesure tout. Voici quatre densités, sans leur étiquette. Pour chaque série, demande-toi où les valeurs s'entassent, et jusqu'où elles peuvent aller.
--- apres ---
Quatre histoires, quatre formes. La hauteur ne compte pas : ce sont les bords, le sommet et la longue traîne qui renseignent.
:::

## Premier pari : sans préférence {#S2}

:::predire ref=K03/1 kp=PROB-201.C3:uniforme confiance=oui titre="Trop tard pour cet affichage"
Ton ordre est parti. Il reste invisible jusqu'au prochain rafraîchissement de l'écran.
--- apres ---
$3$ ms favorables sur $10$. Aucun instant n'est préféré : la probabilité est une longueur divisée par une longueur.
:::

:::carte ref=K04/1 kp=PROB-201.C3:uniforme lire=def-uniforme titre="Le mot : loi uniforme"
$X$ suit la **loi uniforme** sur $[a ; b]$ si sa densité est constante entre $a$ et $b$, et nulle ailleurs :
$$f(x) = \dfrac{1}{b - a}.$$
Moyenne $\dfrac{a + b}{2}$, variance $\dfrac{(b - a)^2}{12}$ : tu les as calculées au chapitre précédent. Attention à la partie qui dépasse.
:::

:::pont ref=K05 kp=PROB-201.C3:uniforme domaine=info titre="« Je ne sais rien, donc c'est uniforme »"
L'analyste ne connaît pas la vitesse des messages dans le câble. Elle la suppose uniforme, puis conclut que la durée du trajet l'est aussi. Vérifie : passe par la répartition.
--- apres ---
Deux messages sur trois, pas un sur deux. « Sans préférence » ne suffit pas : sans préférence pour **quoi** ? Si la vitesse est uniforme, la durée ne l'est pas.
:::

:::recap refs=K04,P1 titre="Sans regarder"
:::

## Deuxième pari : attendre {#S3}

:::predire ref=K06 kp=PROB-201.C3:exponentielle confiance=oui titre="Dix millisecondes, en moyenne"
Plus aucun rythme régulier cette fois : les ordres arrivent quand ils veulent. Parie avant de compter.
--- apres ---
Moins de la moitié. Quelques attentes interminables tirent la moyenne vers le haut, et la plupart restent dessous. Moins de la moitié, mais combien ?
:::

:::manipuler modele=frequence famille=piece ref=K07/1 kp=PROB-201.C3:exponentielle titre="Compte mille attentes" p=0.3679 graine=5 nom_a="plus longue" nom_b="plus courte" experience="attentes comparées à la moyenne" n=0 n_min=0 n_max=1000 n_pas=50 masquer=probabilite
Chaque tirage est une attente, comparée à la moyenne de $10$ ms. Va jusqu'à $1\,000$ et lis la part des plus longues.
--- apres ---
Un peu plus d'une sur trois. Remplace les $10$ ms par $5$ ans ou par $3$ minutes, la part ne bouge pas. Un nombre aussi têtu doit venir de quelque part.
:::

:::estompe ref=K08 kp=PROB-201.C3:exponentielle montrer=1 titre="D'où sort ce nombre têtu ?"
**L'idée** : découper les $10$ ms en tranches. Attendre plus de $10$ ms, c'est trouver toutes les tranches vides.
--- etape but="Couper en dix" ---
Un ordre toutes les $10$ ms en moyenne : une tranche de $1$ ms en contient un avec une probabilité d'environ $\dfrac{1}{10}$, indépendamment des autres.
--- etape but="Toutes vides" ---
$0{,}9^{10} \approx 0{,}349$. Avec cent tranches : $0{,}99^{100} \approx 0{,}366$.
--- etape but="Couper sans fin" ---
$\left(1 - \dfrac{1}{n}\right)^n$ tend vers $e^{-1} \approx 0{,}368$. Pour une attente $t$ : $\left(1 - \dfrac{\lambda t}{n}\right)^n$ tend vers $e^{-\lambda t}$.
:::

:::carte ref=K09/1 kp=PROB-201.C3:exponentielle lire=def-exponentielle titre="Le mot : loi exponentielle"
$T$ suit la **loi exponentielle** de paramètre $\lambda > 0$ si, pour tout $t \geq 0$ :
$$P(T > t) = e^{-\lambda t}.$$
$\lambda$ compte les événements **par unité de temps** ; l'attente moyenne est $\dfrac{1}{\lambda}$. En dérivant la répartition, on obtient la densité $\lambda e^{-\lambda t}$.
:::

:::piege ref=K10 kp=PROB-201.C3:exponentielle confiance=oui titre="Le programme cent fois trop rapide"
--- apres ---
$\lambda = 0{,}1$ **par ms** est une fréquence. L'attente moyenne est l'inverse : $10$ ms **par ordre**. Avant de taper un nombre, dis son unité à voix haute.
:::

:::estompe ref=K11 kp=PROB-201.C3:exponentielle montrer=1 parties=b,c titre="Et l'étalement ?"
Des attentes avec $\lambda = 0{,}25$ par ms. La moyenne est faite. De combien s'écarte-t-on d'elle ?
--- etape but="La moyenne, par la formule du cumul" ---
$E(T) = \int_0^{+\infty} P(T > t)\,\mathrm{d}t = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \dfrac{1}{\lambda}$, soit $4$ ms.
--- etape but="La moyenne du carré, par parties" ---
$E(T^2) = \int_0^{+\infty} t^2\,\lambda e^{-\lambda t}\,\mathrm{d}t = \int_0^{+\infty} 2t\,e^{-\lambda t}\,\mathrm{d}t = \dfrac{2}{\lambda}\,E(T) = \dfrac{2}{\lambda^2}$.
--- etape but="La variance, puis sa racine" ---
$V(T) = \dfrac{2}{\lambda^2} - \dfrac{1}{\lambda^2} = \dfrac{1}{\lambda^2}$, donc $\sigma = \dfrac{1}{\lambda}$ : l'écart-type est égal à la moyenne.
:::

:::carte ref=K12/1 kp=PROB-201.C3:exponentielle titre="À toi : l'instant du milieu"
On cherche un temps à partir d'une probabilité. L'inconnue est dans l'exposant : tu sais quoi faire.
--- apres ---
Une attente sur deux est finie avant $6{,}9$ ms, bien avant la moyenne de $10$ ms. Voilà pourquoi moins de la moitié la dépassent.
:::

:::predire ref=K13 kp=PROB-201.C3:sans-memoire titre="Mille serveurs, trois anniversaires"
Retour à la salle des machines. Cette table vient d'un autre site, où l'on n'a jamais rien remplacé.
--- apres ---
Chaque année emporte environ $18$ % **de ceux qui restent**, la première comme la quatrième. Les survivants ne vieillissent pas : à trois ans, ils repartent comme au premier jour.
:::

:::carte ref=K14 kp=PROB-201.C3:sans-memoire lire=prop-sans-memoire figure=queue titre="Sans mémoire"
Attendre depuis longtemps ne rapproche pas de la fin :
$$P(T > s + t \mid T > s) = P(T > t).$$
Sur le dessin, la fin de la courbe, agrandie, est la courbe entière. Remets la démonstration dans l'ordre.
:::

:::piege ref=K15/1 kp=PROB-201.C3:sans-memoire confiance=oui titre="Et s'ils s'usaient ?"
--- apres ---
Avec l'usure, le risque monte avec l'âge. La loi exponentielle n'est pas « la loi des pannes » : c'est celle des pannes **sans usure**. L'hypothèse décide, pas la formule.
:::

:::pont ref=K16 kp=PROB-201.C3:exponentielle domaine=physique titre="Un noyau n'a pas d'âge"
Un noyau radioactif ne s'use pas non plus. Les physiciens donnent sa **période** : le temps au bout duquel la moitié des noyaux ont disparu. Et la durée de vie moyenne ?
--- apres ---
La période est une médiane, pas une moyenne : elles sont séparées par un facteur $\ln 2$. Un noyau d'iode resté intact depuis un mois a la même chance de tenir jusqu'à demain qu'un noyau tout neuf.
:::

:::recap refs=K09,P5,K12 titre="Sans regarder"
:::

## Troisième pari : mille petites causes {#S4}

:::predire ref=K17 kp=PROB-201.C3:normale confiance=oui titre="La moitié de 95 ?"
Un message traverse des centaines de relais, et chacun ajoute un retard minuscule. À l'arrivée, les retards totaux s'entassent autour de $50$ ms.
--- apres ---
Bien plus que la moitié de $95$ : les messages se serrent près du centre, puis se raréfient très vite. Compte-les pour avoir le nombre.
:::

:::manipuler modele=frequence famille=piece ref=K18 kp=PROB-201.C3:normale titre="Qui arrive vraiment en retard ?" p=0.6827 graine=9 nom_a="à moins de σ" nom_b="plus loin" experience="retards comparés à leur moyenne" n=0 n_min=0 n_max=1000 n_pas=50 masquer=probabilite
La figure compte les messages à moins d'un écart-type de la moyenne. Toi, tu cherches seulement les très lents. La courbe est symétrique : sers-t'en.
--- apres ---
Environ $68$ % au centre, et ce qui reste se partage en deux côtés égaux. Retiens $68$ ; $95$ ; $99{,}7$ % : à moins de un, deux, trois écarts-types.
:::

:::carte ref=K19 kp=PROB-201.C3:normale lire=def-normale figure=trois-cloches titre="Le mot : loi normale"
$X$ suit la **loi normale** $\mathcal{N}(\mu ; \sigma^2)$ si sa densité est
$$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x - \mu)^2}{2\sigma^2}}.$$
$\mu$ place le centre, $\sigma$ règle la largeur. Le second nombre entre parenthèses est la **variance**. On dit aussi loi de Gauss.
:::

:::estompe ref=K20 kp=PROB-201.C3:normale montrer=1 titre="Que fait π dans cette formule ?"
**L'idée** : partir d'une aire déjà connue, puis étirer la courbe deux fois. À chaque étirement, l'aire est multipliée.
--- etape but="Partir de l'aire connue" ---
Démontré avec les coordonnées polaires : $\int_{-\infty}^{+\infty} e^{-u^2}\,\mathrm{d}u = \sqrt{\pi}$.
--- etape but="Premier étirement" ---
$x = \sqrt{2}\,u$ donne $\int_{-\infty}^{+\infty} e^{-x^2/2}\,\mathrm{d}x = \sqrt{2} \times \sqrt{\pi} = \sqrt{2\pi}$.
--- etape but="Déplacer, puis étirer encore" ---
$y = \mu + \sigma x$ : déplacer ne change pas l'aire, étirer la multiplie par $\sigma$. On divise donc par $\sigma\sqrt{2\pi}$, et l'aire totale vaut $1$.
:::

:::manipuler modele=secante ref=K21/1 kp=PROB-201.C3:centrer-reduire titre="Une seule courbe pour toutes les cloches" f="1/(1+exp(-0.07056*x^3-1.5976*x))" a=0 a_min=-3 a_max=2 a_pas=0.25 h=0.5 h_crans=0.5,1,1.5,2,2.5,3 x_min=-4 x_max=5 nom_x="z (écarts-types)" nom_y="part des cas sous z" sans=formule,derivee
Traduis chaque borne en nombre d'écarts-types depuis la moyenne. Place les deux points, lis leurs hauteurs. Courbe tracée avec une formule approchée.
--- apres ---
Pourcentages, millisecondes, kilos : une fois comptées en écarts-types, toutes les lois normales deviennent la même. Il suffit d'une courbe, ou d'une petite table.
:::

:::carte ref=K22/1 kp=PROB-201.C3:centrer-reduire lire=prop-centrer titre="Centrer, réduire, lire"
Si $X$ suit $\mathcal{N}(\mu ; \sigma^2)$, alors $Z = \dfrac{X - \mu}{\sigma}$ suit $\mathcal{N}(0 ; 1)$, et
$$P(X \leq x) = \Phi\left(\dfrac{x - \mu}{\sigma}\right).$$
$\Phi$ est la répartition de $Z$ : la courbe que tu viens de lire. Par symétrie, $\Phi(-z) = 1 - \Phi(z)$.
:::

:::exemple ref=K23 kp=PROB-201.C3:centrer-reduire pourquoi_apres=1 titre="À l'envers : la pire semaine sur cent"
Le même titre : sa variation sur une semaine suit $\mathcal{N}(0{,}5 ; 3^2)$, en %. Quelle perte n'est dépassée qu'une semaine sur cent ?
--- etape but="Trouver z du bon côté" ---
$\Phi(2{,}33) \approx 0{,}99$ laisse $1$ % à droite. Une perte est à gauche : par symétrie, $z = -2{,}33$.
--- etape but="Défaire la réduction, puis le centrage" ---
On multiplie par l'écart-type, on ajoute la moyenne : $0{,}5 - 2{,}33 \times 3 \approx -6{,}5$.
--- etape but="Le dire" ---
Une semaine sur cent, la perte dépasse $6{,}5$ %. Les banques appellent ce seuil la **valeur en risque** (en anglais *value at risk*).
:::

:::piege ref=K24 kp=PROB-201.C3:centrer-reduire confiance=oui titre="Trente et un pour cent ?"
--- apres ---
Nos cours écrivent la variance, $\mathcal{N}(0{,}5 ; 3^2)$ ; Python demande l'écart-type, `NormalDist(0.5, 3)`. Avec le bon nombre, la réponse est $0{,}067$, comme sur la courbe. Et `NormalDist(0.5, 3).inv_cdf(0.01)` rend $-6{,}48$.
:::

:::recap refs=K22,P3,P6 titre="Sans regarder"
:::

## Quatrième pari : un prix ne descend pas sous zéro {#S5}

:::predire ref=K25 kp=PROB-201.C3:log-normale confiance=oui titre="La cloche passe sous zéro"
L'analyste aime tant sa cloche qu'elle l'emploie partout, même pour le prix d'une action dans dix ans.
--- apres ---
Une chance sur cinq de finir sous zéro, alors qu'une action ne vaut jamais moins que rien. Le calcul est juste, la **forme** est fausse.
:::

:::manipuler modele=secante ref=K26/1 kp=PROB-201.C3:log-normale titre="Le hasard monte dans l'exposant" f="100*exp(x)" a=0 h=1 h_crans=-1,-0.5,0.5,1 x_min=-1.2 x_max=1.2 sans=derivee,formule nom_x="hasard x" nom_y="prix final (€)"
Au lieu d'ajouter le hasard au prix, on le met en exposant : $100\,e^x$. Place le second point en $0{,}5$, puis en $-0{,}5$, et note les deux prix.
--- apres ---
L'exponentielle étire les hausses et comprime les baisses. Le prix reste positif, et la moyenne passe au-dessus de $100$ € alors que le hasard, lui, était symétrique.
:::

:::carte ref=K27/1 kp=PROB-201.C3:log-normale lire=def-log-normale titre="Le mot : loi log-normale"
$S$ suit une **loi log-normale** si $S = s_0\,e^X$, avec $s_0 > 0$ et $X$ normale. Le hasard normal est dans $X = \ln\dfrac{S}{s_0}$, le **rendement logarithmique**. Pour une probabilité, on passe par la répartition :
$$P(S \leq s) = P\left(X \leq \ln\dfrac{s}{s_0}\right).$$
:::

:::estompe ref=K28 kp=PROB-201.C3:log-normale montrer=1 titre="Perdre plus de 20 % en un an"
Une action vaut $100$ €. Dans un an, $S = 100\,e^X$ avec $X$ de loi $\mathcal{N}(0 ; 0{,}2^2)$ (exemple fictif). On cherche $P(S < 80)$.
--- etape but="Passer au logarithme" ---
$S < 80$ veut dire $X < \ln 0{,}8 \approx -0{,}223$.
--- etape but="Centrer et réduire" ---
$z = \dfrac{-0{,}223 - 0}{0{,}2} \approx -1{,}12$.
--- etape but="Lire" ---
$\Phi(-1{,}12) = 1 - \Phi(1{,}12) \approx 0{,}131$ : environ une année sur huit.
:::

:::predire ref=K29 kp=PROB-201.C3:log-normale confiance=oui titre="« En moyenne, il gagne 65 % »"
La brochure du jeton ne ment pas : la moyenne est juste. Mais une moyenne ne dit pas combien de gens la touchent.
--- apres ---
Moins d'un tiers. La moyenne est portée par quelques prix énormes que presque personne ne verra. Le programme suivant met les deux centres côte à côte.
:::

:::python kp=PROB-201.C3:log-normale titre="Dix mille futurs pour un jeton"
```python
from math import exp
from random import seed, gauss
# gauss(0, 1) tire un nombre Z
seed(3)
prix = []
for i in range(10001):
    prix.append(100 * exp(gauss(0, 1)))
prix.sort()
print(round(prix[5000]))
print(round(sum(prix) / 10001))
```
```sortie
100
166
```
--- apres ---
Le prix du milieu de la liste est resté à $100$ € : une fois sur deux, on perd. La moyenne simulée, elle, tourne autour de $165$ €. « En moyenne » et « le plus souvent » sont deux questions.
:::

:::estompe ref=K30 kp=PROB-201.C3:log-normale montrer=1 figure=deux-centres titre="D'où vient cette moyenne ?"
**L'idée** : faire entrer $e^{\sigma z}$ dans la cloche. On retrouve une cloche, déplacée, dont on connaît l'aire.
--- etape but="Écrire la moyenne" ---
$E(e^{\sigma Z}) = \dfrac{1}{\sqrt{2\pi}} \int_{-\infty}^{+\infty} e^{\sigma z - \frac{z^2}{2}}\,\mathrm{d}z$.
--- etape but="Compléter le carré" ---
$\sigma z - \dfrac{z^2}{2} = \dfrac{\sigma^2}{2} - \dfrac{(z - \sigma)^2}{2}$ : développe pour vérifier.
--- etape but="Reconnaître une cloche" ---
$e^{\sigma^2/2}$ sort de l'intégrale. Le reste est l'aire de $\mathcal{N}(\sigma ; 1)$, qui vaut $1$. Donc $E(e^{\sigma Z}) = e^{\sigma^2/2}$.
:::

:::recap refs=K27,P4 titre="Sans regarder"
:::

## Choisir, et se méfier {#S6}

:::classer ref=K31 kp=PROB-201.C3:choisir titre="Quelle loi pour quelle histoire ?"
Trois questions, dans cet ordre. Coincé entre deux bornes, sans préférence ? Une attente, sans usure ? Des petites causes qui s'**ajoutent**, ou qui se **multiplient** ?
--- apres ---
Une loi est un résumé d'histoire. Quand elle ne raconte pas la bonne, aucun calcul ne la rattrape.
:::

:::pont ref=K32 kp=PROB-201.C3:choisir domaine=finance titre="Une séance de trop"
Tout est réel cette fois. En 2025, un fonds qui suit les $500$ grandes entreprises américaines du S&P 500 a connu $250$ séances. Mesure la pire avec la cloche.
--- apres ---
Elle a pourtant eu lieu. La loi normale décrit bien les séances ordinaires et très mal les extrêmes. On l'emploie pour le centre ; pour les queues, un gérant prudent ne lui fait pas confiance.
:::

:::carte ref=K33 kp=PROB-201.C3:choisir titre="À toi : relis le rapport de l'analyste"
Elle a fait des progrès. Il reste des erreurs, et aucune n'est une erreur de calcul.
--- apres ---
Les deux erreurs ont la même source : la loi est bonne ailleurs, ou à un autre moment. Cherche toujours **quand** l'hypothèse a été vraie.
:::

:::recap refs=K15,K26 titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K34 kp=PROB-201.C3:sans-memoire titre="À toi : le dernier à sortir"
Ces questions se jouent à voix haute, en quatre temps. **Je nomme** ce que je cherche. **J'encadre** avant de calculer. **Je calcule** par le chemin le plus court. **Je contrôle** sur un cas extrême. La solution te les montre en entier.
--- apres ---
En deux phrases : « Quand un guichet se libère, le client qui reste n'a aucune avance sur moi, puisque la loi est sans mémoire : une chance sur deux. Si les services duraient presque tous le même temps, je sortirais presque sûrement le dernier. »
:::

:::carte ref=K35 kp=PROB-201.C3:exponentielle confiance=oui titre="À toi : deux écrans, la même moyenne"
Nomme, encadre, puis choisis la première phrase que tu dirais.
--- apres ---
En deux phrases : « Avec un rythme régulier, j'attends en moyenne une demi-période ; au hasard, j'attends une période entière, comme si je venais d'arriver après un rafraîchissement. Entre les deux, tout dépend de la régularité : à moyenne égale, l'irrégularité se paie en attente. »
:::

:::carte ref=K36 kp=PROB-201.C3:centrer-reduire confiance=oui titre="À toi : la ligne fausse"
Un candidat a répondu à voix haute. Trouve l'endroit où il dérape, puis finis à sa place.
--- apres ---
En deux phrases : « Le seuil passe de $4$ à $3{,}33$ écarts-types, et si loin dans la queue la probabilité est multipliée par plus de $13$. Près du centre, le même choc ne changerait presque rien. »
:::

:::carte ref=K37 kp=PROB-201.C3:normale titre="À toi : la moitié droite de la cloche"
Tu touches les hausses, tu ne paies pas les baisses. Combien cela vaut-il en moyenne ? Une primitive suffit : cherche la dérivée de $e^{-z^2/2}$.
--- apres ---
En deux phrases : « La moyenne de la partie positive d'une loi normale centrée vaut $0{,}4$ écart-type, donc environ $4$ € ici. Ce droit vaut d'autant plus que le prix est agité, et le résultat suppose une variation normale de moyenne nulle. »
:::

:::carte ref=K38 kp=PROB-201.C3:log-normale confiance=oui titre="À toi : 50 centimes pour gagner 1 €"
La moyenne du prix final est $100\,e^{0{,}02} \approx 102{,}02$ €. Elle dépasse le seuil. Est-ce un argument ?
--- apres ---
En deux phrases : « Ce contrat paie une probabilité, pas une moyenne : la médiane est à $100$, donc dépasser $101$ arrive moins d'une fois sur deux. Une volatilité plus forte me rapprocherait d'une chance sur deux sans jamais y arriver. »
:::
