## Trois placements, un seul pari {#S1}

:::mission ref=K01 kp=PORT-502.C4:cache retour=S4 titre="Trois placements, un seul pari"
Pense à une récession.
--- apres ---
Un **facteur** est une cause commune. Deux placements aux noms différents peuvent dépendre du même.
:::

:::predire ref=K02 kp=PORT-502.C4:expo titre="Suivre à moitié"
Les dettes bougent aussi.
--- apres ---
**Exposition** : la part du mouvement du facteur que suit un placement.
:::

## Mesurer une exposition {#S2}

:::estompe ref=K03 kp=PORT-502.C4:expo montrer=0 titre="Trois lignes, deux nombres"
**L'idée** : une moyenne pondérée par facteur.
--- etape but="La croissance" ---
Chaque part, fois son exposition.
--- etape but="Les taux" ---
La même chose, avec l'autre liste.
--- etape but="Un choc" ---
Exposition, fois mouvement du facteur.
:::

:::classer ref=K04 kp=PORT-502.C4:expo titre="Qu'est-ce qui lui fait mal ?"
Cherche la cause, pas le nom.
:::

:::piege ref=K05 kp=PORT-502.C4:expo confiance=oui titre="« Seulement 50 % d'actions »"
Regarde l'autre moitié.
--- apres ---
La part d'actions mesure-t-elle le risque ? Non : les autres lignes suivent aussi l'économie.
:::

:::carte ref=K07 kp=PORT-502.C4:expo titre="Et en euros ?"
Du facteur à ta poche.
:::

:::recap refs=P1,K06/1 kp=PORT-502.C4:expo titre="L'exposition d'un mélange"
:::

## Le risque de chaque facteur {#S3}

:::predire ref=K08 kp=PORT-502.C4:risque titre="Un facteur, à moitié"
Tu suis la moitié du mouvement.
--- apres ---
Risque apporté = exposition **fois** écart type du facteur.
:::

:::estompe ref=K09 kp=PORT-502.C4:risque montrer=0 titre="Deux facteurs, un total"
**L'idée** : un risque par facteur, puis les carrés.
--- etape but="La croissance" ---
Petite exposition, facteur nerveux.
--- etape but="Les taux" ---
Grande exposition, facteur calme.
--- etape but="Le total" ---
Racine de la somme des carrés.
:::

:::carte ref=K10 kp=PORT-502.C4:risque titre="Qui fait le risque ?"
On compare des carrés.
:::

:::piege ref=K11 kp=PORT-502.C4:risque confiance=oui titre="Enlever 8 à 10"
Que reste-t-il vraiment ?
--- apres ---
Retire-t-on un écart type par une soustraction ? Non, on soustrait des carrés.
:::

:::exemple ref=K12/2 kp=PORT-502.C4:risque pourquoi_apres=1 titre="Facteurs et titres"
Facteurs : 4 %. Risque propre : 3 %.
--- etape but="Les carrés" ---
$16 + 9 = 25$.
--- etape but="La racine" ---
$\sqrt{25} = 5$ %.
:::

:::carte ref=K13 kp=PORT-502.C4:risque titre="Trois cents titres"
Qu'ont-ils tous en commun ?
:::

:::recap refs=P2,K12/1 kp=PORT-502.C4:risque titre="Additionner des risques"
:::

## Les faux abris {#S4}

:::predire ref=K14 kp=PORT-502.C4:cache titre="Des dettes qui ressemblent à des actions"
L'emprunteur est fragile.
--- apres ---
Une dette fragile porte deux facteurs : les taux, et l'**économie**.
:::

:::estompe ref=K15 kp=PORT-502.C4:cache montrer=0 figure=liens titre="Cinq fonds, un seul fil"
**L'idée** : traduire des noms en actions pures.
--- etape but="La moyenne" ---
Cinq parts égales.
--- etape but="La traduction" ---
Des actions pures valent 1.
--- etape but="La récession" ---
Tu suis la moyenne.
:::

:::classer ref=K17 kp=PORT-502.C4:cache titre="Un vrai ajout ?"
Nouveau facteur, ou nouveau nom ?
:::

:::piege ref=K16 kp=PORT-502.C4:cache confiance=oui titre="Le fonds qui ne bouge jamais"
À quel rythme calcule-t-on son prix ?
--- apres ---
Un prix immobile prouve-t-il un risque faible ? Non : on le mesure trop rarement.
:::

:::carte ref=K19 kp=PORT-502.C4:cache titre="Voir à travers un fonds"
Tu n'as que ses rendements.
:::

:::recap refs=P3,K18/1 kp=PORT-502.C4:cache titre="La perte d'un mélange"
:::

## Équilibrer {#S5}

:::predire ref=K20 kp=PORT-502.C4:equilibre titre="60/40, vraiment ?"
Compare les risques, pas les euros.
--- apres ---
Un portefeuille équilibré en argent peut être très **déséquilibré** en risque.
:::

:::estompe ref=K21 kp=PORT-502.C4:equilibre montrer=0 figure=balance titre="Six pour cent chacun"
**L'idée** : partir du risque voulu, remonter à la position.
--- etape but="Le nerveux" ---
Peu suffit.
--- etape but="Le calme" ---
Il en faut beaucoup.
--- etape but="L'emprunt" ---
Ce qui dépasse ton euro.
:::

:::manipuler ref=K22 kp=PORT-502.C4:equilibre modele=fonction famille=affine m=5 p=0 x=0.4 x_min=0 x_max=2.6 x_pas=0.1 niveau=8 y_min=0 y_max=13 nom_x="exposition aux taux" nom_y="risque apporté" unite_y=% sans=formule,racines masquer=antecedent titre="Monter au même niveau"
Rejoins le risque de la croissance.
:::

:::piege ref=K23 kp=PORT-502.C4:equilibre confiance=oui titre="Équilibré, donc protégé ?"
De quoi est-il plein ?
--- apres ---
L'équilibre supprime-t-il les mauvaises années ? Non : il change celles qui font mal.
:::

:::recap refs=P4,K24/1 kp=PORT-502.C4:equilibre titre="Un poids juste pour chacun"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=PORT-502.C4:equilibre lire=def-exposition titre="Des noms aux facteurs"
Que fais-tu en dernier ?
:::

:::piege ref=K26 kp=PORT-502.C4:expo confiance=oui titre="Une mesure de cinq ans"
Le fonds a vécu depuis.
--- apres ---
Une exposition reste-t-elle fixe ? Non : on la remesure régulièrement.
:::

:::carte ref=K27 kp=PORT-502.C4:risque titre="Le choix des titres compte-t-il ?"
Compare les carrés.
:::

:::carte ref=K28 kp=PORT-502.C4:cache titre="Réduire sans vendre ses fonds"
Un contrat à terme enlève de l'exposition.
:::

:::carte ref=K29 kp=PORT-502.C4:equilibre titre="La question du 60/40"
Réponds avec deux nombres en tête.
:::

:::recap refs=K30/1,K30/2 kp=PORT-502.C4:risque titre="Le poids de la croissance"
:::
