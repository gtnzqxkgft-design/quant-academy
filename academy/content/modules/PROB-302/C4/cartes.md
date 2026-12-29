## Deux fois les mêmes lignes {#S1}

:::mission ref=K01 kp=PROB-302.C4:memoire retour=S6 titre="Deux fois les mêmes lignes"
Un copier-coller de trop, et l'étude semble plus sûre.
--- apres ---
Une erreur type compte les informations. Si les observations se répètent, ou n'ont pas toutes le même bruit, le compte est faux. Et cela se répare.
:::

:::predire ref=K02 kp=PROB-302.C4:eventail titre="Une marge pour tous"
Une boutique, un hypermarché.
--- apres ---
C'est l'**hétéroscédasticité** : un mot long pour dire que la dispersion n'est pas la même partout.
:::

## L'éventail {#S2}

:::classer ref=K03 kp=PROB-302.C4:eventail titre="Qu'est-ce qui tient encore ?"
La dispersion change. Fais le tri dans le tableau du logiciel.
:::

:::carte ref=K07 kp=PROB-302.C4:eventail titre="Expliquer les erreurs"
Une idée simple : et si $x$ prévoyait la taille des erreurs ?
:::

:::carte ref=K04/1 kp=PROB-302.C4:eventail lire=prop-bp titre="Le test de Breusch-Pagan"
Une multiplication, puis un seuil.
:::

:::carte ref=K05 kp=PROB-302.C4:eventail titre="Un petit R², une grande alerte"
Compare au seuil.
:::

:::piege ref=K06 kp=PROB-302.C4:eventail confiance=oui titre="Rien trouvé, donc rien ?"
Quinze points, un test muet.
--- apres ---
L'absence de preuve n'est pas la preuve de l'absence. Surtout avec peu de données.
:::

:::recap refs=P1,K04/2 kp=PROB-302.C4:eventail titre="Une statistique, deux études"
:::

## White {#S3}

:::estompe ref=K08 kp=PROB-302.C4:white montrer=0 titre="À chacun sa dispersion"
**L'idée** : chaque groupe apporte son propre bruit.
--- etape but="Les jours calmes" ---
$100 \div 100^2 = 0{,}01$.
--- etape but="Les jours d'annonce" ---
$99 \div 10^2 = 0{,}99$.
--- etape but="La différence" ---
$\sqrt{0{,}01 + 0{,}99} = 1$.
:::

:::exemple ref=K09/1 kp=PROB-302.C4:white pourquoi_apres=1 titre="La même idée, pour une pente"
La somme des $(x_i - \bar{x})^2 e_i^2$ vaut 27, et $S = 3$.
--- etape but="Le bas" ---
$S^2 = 9$.
--- etape but="La variance" ---
$27 \div 9 = 3$.
:::

:::carte ref=K10 kp=PROB-302.C4:white lire=prop-white titre="Quand cela change tout"
Pense au point qui tient le bout de la règle.
:::

:::carte ref=K11 kp=PROB-302.C4:white titre="Un seul bouton"
Que fait-il au tableau ?
:::

:::piege ref=K22 kp=PROB-302.C4:white confiance=oui titre="« C'est robuste »"
Le mot rassure toute la salle.
--- apres ---
Robuste à quoi ? C'est la bonne question à poser.
:::

:::recap refs=P2,K09/2 kp=PROB-302.C4:white titre="Au carré, en bas"
:::

## La mémoire {#S4}

:::classer ref=K13 kp=PROB-302.C4:memoire figure=trois-suites titre="Trois suites"
Le temps va de gauche à droite.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=-0.2 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=120 nom_x="jours" nom_y="choc restant" sans=formule ref=K12 kp=PROB-302.C4:memoire titre="L'écho d'un choc"
Avance, un jour à la fois.
--- apres ---
Plus $\rho$ est proche de 1, plus l'écho dure.
:::

:::carte ref=K14/1 kp=PROB-302.C4:memoire lire=prop-dw titre="Un nombre pour la mémoire"
$\rho$ compare chaque résidu au précédent.
:::

:::classer ref=K15 kp=PROB-302.C4:memoire titre="Lire Durbin-Watson"
Trois études, trois valeurs.
:::

:::predire ref=K16/1 kp=PROB-302.C4:memoire titre="Combien de jours, vraiment ?"
Des jours qui se ressemblent apprennent moins.
--- apres ---
Avec une mémoire de 0,5, deux jours sur trois ne t'apprennent rien de neuf sur la moyenne.
:::

:::estompe ref=K17 kp=PROB-302.C4:memoire montrer=0 titre="Un t qui fond"
**L'idée** : la variance, sa racine, puis le test.
--- etape but="La variance" ---
$1{,}6 \div 0{,}4 = 4$.
--- etape but="L'erreur type" ---
$\sqrt{4} = 2$.
--- etape but="Le test" ---
$3 \div 2 = 1{,}5$.
:::

:::carte ref=K23 kp=PROB-302.C4:memoire titre="Les élèves d'une même classe"
La ressemblance n'a pas besoin du temps.
:::

:::recap refs=P3,K14/3,K24/2 kp=PROB-302.C4:memoire titre="Mémoire et groupes"
:::

## Newey-West {#S5}

:::predire ref=K18/1 kp=PROB-302.C4:newey titre="Deux mois qui se tiennent la main"
La somme de deux termes liés.
--- apres ---
Une moyenne est une somme. Si ses termes sont liés, il faut compter les liens : c'est toute l'idée de Newey-West.
:::

:::carte ref=K19/1 kp=PROB-302.C4:newey lire=prop-nw titre="Des poids qui baissent"
Les voisins proches comptent plus.
:::

:::carte ref=K20 kp=PROB-302.C4:newey titre="Le calcul complet"
Trois nombres du logiciel, une marge.
:::

:::carte ref=K21/1 kp=PROB-302.C4:newey titre="Combien de retards ?"
Deux périodes, un morceau commun.
:::

:::recap refs=P4,K18/2,K19/3 kp=PROB-302.C4:newey titre="Liens et poids"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PROB-302.C4:newey titre="Devant le comité"
La même stratégie, deux erreurs types.
:::

:::carte ref=K26 kp=PROB-302.C4:newey titre="Un fonds très calme"
Trop calme ?
:::

:::carte ref=K27/1 kp=PROB-302.C4:newey titre="De un à deux mois"
La règle de la racine du temps a une condition.
:::

:::carte ref=K30/1 kp=PROB-302.C4:newey titre="Dix ans d'histoire"
Compte les années qui ne partagent rien.
:::

:::classer ref=K28 kp=PROB-302.C4:newey titre="Le bon remède"
Trois études, trois façons de naître.
:::

:::piege ref=K29 kp=PROB-302.C4:newey confiance=oui titre="Encore plus prudent ?"
Deux ans de données, dix-huit retards.
--- apres ---
Plus de prudence dans la formule ne remplace pas plus de données.
:::

:::recap refs=K27/2,K24/3 kp=PROB-302.C4:newey titre="Deux corrections de tête"
:::
