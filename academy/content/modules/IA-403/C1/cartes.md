## Deux filtres sur la table {#S1}

:::mission ref=K01 kp=IA-403.C1:erreurs retour=S2 titre="Deux filtres sur la table"
Un seul sera branché demain matin. On te demande un chiffre.
--- apres ---
**Un score ne vaut que pour les cas où il a été compté.** Sur ses exemples, un modèle peut réciter. Sur des cas nouveaux tirés au sort, ses fautes renseignent sur la suite, avec une marge que l'on sait calculer.
:::

:::predire ref=K02 kp=IA-403.C1:choix titre="Dix piles de suite"
La salle applaudit la gagnante.
--- apres ---
**Choisir après avoir vu fausse la mesure.** La gagnante a été désignée par ses lancers. Un modèle gardé parce qu'il a le meilleur score sur un test est dans la même situation.
:::

## Deux erreurs {#S2}

:::predire ref=K04 kp=IA-403.C1:erreurs titre="Le cahier"
Il connaît ses messages sur le bout des doigts.
--- apres ---
**L'erreur mesurée** est la part de fautes sur des cas que l'on a comptés. **L'erreur vraie** est la chance de se tromper sur un nouveau cas de la même source. On les appelle aussi risque empirique et risque vrai.
:::

:::exemple ref=K03/3 kp=IA-403.C1:erreurs pourquoi_apres=1 titre="Une erreur vraie, à la main"
Messages courts : 0,9 du total, erreur 0,02. Messages longs : erreur 0,5.
--- etape but="Le poids de chaque sorte" ---
Courts : $0{,}9 \times 0{,}02 = 0{,}018$. Longs : $0{,}1 \times 0{,}5 = 0{,}05$.
--- etape but="La somme" ---
$0{,}018 + 0{,}05 = 0{,}068$. Les messages longs sont rares, et ils causent pourtant la plupart des fautes.
:::

:::classer ref=K05 kp=IA-403.C1:erreurs titre="Trois nombres, trois sens"
Le rapport les a mis dans la même colonne.
:::

:::carte ref=K06 kp=IA-403.C1:erreurs lire=def-erreurs titre="Le cahier, en code"
Le monde entier tient ici en trois cas.
:::

:::carte ref=K07 kp=IA-403.C1:erreurs titre="Tout retenir ?"
Un million d'images dans un cahier.
:::

:::piege ref=K08 kp=IA-403.C1:erreurs confiance=oui titre="« Zéro faute »"
Le graphique touche le bas.
--- apres ---
Comment trancher ? **Donne-lui des cas nouveaux de la même source.** Le cahier s'y effondre. Un modèle qui a saisi la règle y garde à peu près sa note.
:::

:::recap refs=P1,K03/1 kp=IA-403.C1:erreurs titre="Les deux erreurs"
:::

## Une mesure qui tremble {#S3}

:::predire ref=K09 kp=IA-403.C1:tremble titre="Deux tests, le même modèle"
Rien n'a bougé entre lundi et mardi.
--- apres ---
**L'erreur mesurée dépend du tirage des cas.** Elle tourne autour de l'erreur vraie. Reste à savoir de combien elle s'en écarte d'habitude : c'est son écart type.
:::

:::estompe ref=K10 kp=IA-403.C1:tremble montrer=0 titre="De un cas à vingt-cinq"
**L'idée** : une erreur mesurée est une moyenne de 0 et de 1.
--- etape but="La moyenne d'un cas" ---
Une faute compte 1.
--- etape but="La variance d'un cas" ---
La moyenne du carré, moins le carré de la moyenne.
--- etape but="La variance de la moyenne" ---
Les cas indépendants se compensent en partie.
--- etape but="L'écart type" ---
On revient à l'unité de départ.
:::

:::exemple ref=K11/3 kp=IA-403.C1:tremble pourquoi_apres=1 titre="Cent cas, à une chance sur deux"
Erreur vraie 0,5, test de 100 cas.
--- etape but="Un seul cas" ---
$0{,}5 \times 0{,}5 = 0{,}25$. C'est la plus grande variance possible pour une note de 0 ou 1.
--- etape but="La moyenne de cent" ---
$\sqrt{0{,}25 / 100} = 0{,}05$. Une mesure de 0,45 ou de 0,55 n'a donc rien de surprenant.
:::

:::carte ref=K12 kp=IA-403.C1:tremble lire=prop-tremble titre="Compter les mauvais tirages"
On passe en revue tous les nombres de fautes possibles.
:::

:::carte ref=K13 kp=IA-403.C1:tremble titre="Deux fois plus précis"
Le client veut une décimale plus sûre.
:::

:::piege ref=K14 kp=IA-403.C1:tremble confiance=oui titre="« A est meilleur »"
Deux fautes contre trois.
--- apres ---
Que regarder d'abord ? **Les cas où A et B ne répondent pas pareil.** Eux seuls les départagent. S'il y en a un ou deux, il faut d'autres cas.
:::

:::recap refs=P2,K11/1 kp=IA-403.C1:tremble titre="Le tremblement"
:::

## Borner l'écart {#S4}

:::predire ref=K15 kp=IA-403.C1:borne titre="Deux fois plus de cas"
Le plafond affiché est de 10 %.
--- apres ---
**Le nombre de cas est dans l'exposant.** L'inégalité de Hoeffding donne ce plafond pour tout modèle fixé, sans connaître son erreur vraie : $2e^{-2n\varepsilon^2}$, pour $n$ cas et un écart $\varepsilon$.
:::

:::exemple ref=K16/3 kp=IA-403.C1:borne pourquoi_apres=1 titre="600 cas, 5 points d'écart"
Quel risque de se tromper de 0,05 ou plus ?
--- etape but="L'exposant" ---
$2 \times 600 \times 0{,}05^2 = 3$.
--- etape but="Le plafond" ---
$2e^{-3} \approx 0{,}100$. Au plus une chance sur dix, quelle que soit l'erreur vraie du modèle.
:::

:::manipuler ref=K20 kp=IA-403.C1:borne modele=fonction famille=exponentielle u0=200 taux=-0.5 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=200 niveau=25 nom_x="paquets de 100 cas" nom_y="plafond du risque (%)" sans=formule masquer=antecedent titre="Paquet après paquet"
Ajoute des paquets. Où la courbe croise-t-elle la ligne ?
--- apres ---
**Au début, le plafond dépasse 100 % et ne dit rien.** Ensuite, il s'écrase vite : trois paquets de plus le divisent encore par 8.
:::

:::estompe ref=K17 kp=IA-403.C1:borne montrer=0 titre="Du risque à la marge"
**L'idée** : on fixe le risque, on cherche l'écart.
--- etape but="Isoler l'exponentielle" ---
L'exposant change de signe quand on passe à l'inverse.
--- etape but="Défaire l'exponentielle" ---
Le logarithme népérien.
--- etape but="Isoler l'écart" ---
Il est encore au carré.
--- etape but="Annoncer" ---
Que dire à quelqu'un qui craint le pire ?
:::

:::carte ref=K18 kp=IA-403.C1:borne lire=prop-hoeffding titre="La marge, en code"
Deux nombres entrent, un écart sort.
:::

:::estompe ref=K19 kp=IA-403.C1:borne montrer=0 titre="D'où sort cet exposant ?"
**L'idée** : une famille de plafonds, on garde le plus bas.
--- etape but="Le meilleur réglage" ---
Là où la dérivée de $G$ s'annule.
--- etape but="La valeur atteinte" ---
Deux termes qui se retranchent.
--- etape but="Tous les cas" ---
Chaque cas apporte le même gain.
--- etape but="Les deux côtés" ---
Trop haut, ou trop bas.
:::

:::carte ref=K21 kp=IA-403.C1:borne titre="Un risque de 1,64"
La calculatrice est formelle.
:::

:::recap refs=P3,K16/1 kp=IA-403.C1:borne titre="La borne"
:::

## Quand la garantie tombe {#S5}

:::classer ref=K22 kp=IA-403.C1:choix titre="La marge, oui ou non"
Trois équipes, 500 cas chacune.
:::

:::exemple ref=K23/3 kp=IA-403.C1:choix pourquoi_apres=1 titre="Le champion du hasard"
192 modèles à pile ou face, 6 questions. Erreur vraie de chacun : 0,5.
--- etape but="Combien de sans-faute" ---
$192 / 2^6 = 3$, en moyenne.
--- etape but="Et la borne ?" ---
Pour un modèle fixé d'avance, un écart de 0,5 a un risque d'au plus $2e^{-3} \approx 0{,}10$. Pour le meilleur des 192, il arrive dans 95 % des cas.
:::

:::carte ref=K24 kp=IA-403.C1:choix titre="Le meilleur de vingt"
Aucun des vingt ne sait quoi que ce soit.
:::

:::carte ref=K26 kp=IA-403.C1:choix titre="Une annonce qui tient"
L'enveloppe du test est encore fermée.
:::

:::piege ref=K25 kp=IA-403.C1:choix confiance=oui titre="« L'ancien test était usé »"
La phrase circule, et elle paraît logique.
--- apres ---
Le danger existe : en 2015, Dwork et ses collègues rappellent que les garanties habituelles supposent une analyse choisie **avant** de voir les données. Mais un danger possible n'est pas une cause établie.
:::

:::recap refs=P4,K23/1 kp=IA-403.C1:choix titre="Les conditions"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C1:erreurs titre="« 1 %, puis 14 % »"
Elle pose les deux chiffres côte à côte.
--- apres ---
En deux phrases : **« Je retiens les 14 %, avec leur marge. Les 13 points d'écart me disent où travailler : plus d'exemples, ou un modèle plus simple. »**
:::

:::predire ref=K29 kp=IA-403.C1:tremble titre="« Vous signez ? »"
Le stylo est déjà sorti.
--- apres ---
En deux phrases : **« Je me demande quel mauvais modèle aurait donné le même résultat. S'il y arrive une fois sur cinq, je demande plus de cas. »**
:::

:::predire ref=K28 kp=IA-403.C1:borne titre="« Un oubli ? »"
Il pointe la formule au tableau.
--- apres ---
Donne aussi la limite : **« Si je choisis le modèle avec ces mêmes cas, la borne ne vaut plus telle quelle. Il faut alors compter tout ce que j'aurais pu choisir. »**
:::

:::carte ref=K30 kp=IA-403.C1:choix titre="« Quelle expérience ? »"
Deux explications, une seule baisse.
:::

:::recap refs=K11/2,K16/2 kp=IA-403.C1:borne titre="Avant de partir"
:::
