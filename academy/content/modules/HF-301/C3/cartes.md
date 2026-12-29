## Tout baisse, et tu gagnes {#S1}

:::mission ref=K01 kp=HF-301.C3:paire retour=S7 figure=deux-baisses titre="Tout baisse, et tu gagnes"
Deux actions, une mauvaise journée.
--- apres ---
Un fonds *long/short* achète des actions et en vend d'autres. Son résultat dépend de l'écart entre les deux camps.
:::

:::predire ref=K02 kp=HF-301.C3:these titre="Sûr, mais pas daté"
Ta conviction est forte. Le calendrier est vide.
--- apres ---
Résultats trimestriels, dette à rembourser, décision d'un juge : voilà des dates qui obligent le marché à regarder.
:::

## De l'idée à la position {#S2}

:::classer ref=K03 kp=HF-301.C3:these titre="Acheter, vendre, passer"
Compare ton avis à celui du marché.
:::

:::exemple ref=K04/1 kp=HF-301.C3:these pourquoi_apres=1 titre="Combien à gagner ?"
Une action cote 20 €. Tu l'estimes à 23 €.
--- etape but="L'écart" ---
$23 - 20 = 3$ €.
--- etape but="Par euro payé" ---
$3 \div 20 = 15$ %.
:::

:::carte ref=K06 kp=HF-301.C3:these lire=met-these titre="Le chemin d'une idée"
Quatre gestes, un seul ordre utile.
:::

:::estompe ref=K05 kp=HF-301.C3:these montrer=0 titre="Et si tu as tort ?"
**L'idée** : comparer le gain espéré à la perte redoutée.
--- etape but="Raison" ---
De 50 à 65 : $+30$ %.
--- etape but="Tort" ---
De 50 à 45 : $-10$ %.
--- etape but="Le rapport" ---
$30 \div 10 = 3$.
:::

:::piege ref=K07 kp=HF-301.C3:these confiance=oui titre="La meilleure du secteur"
Une phrase entendue dans tous les dîners.
--- apres ---
L'erreur est si courante que des fonds gagnent leur vie de l'autre côté : ils vendent les actions que tout le monde admire trop.
:::

:::recap refs=P1,K04/2 kp=HF-301.C3:these titre="Le potentiel"
:::

## Marché ou talent ? {#S3}

:::carte ref=K10 kp=HF-301.C3:attribution titre="Deux camps, un résultat"
Les deux paniers montent.
:::

:::exemple ref=K08/1 kp=HF-301.C3:attribution pourquoi_apres=1 titre="Ce que la Bourse a donné"
Un fonds a un bêta de 0,6. La Bourse gagne 15 %.
--- etape but="Le lien" ---
Pour 1 % de Bourse, le fonds bouge de 0,6 %.
--- etape but="La part du marché" ---
$0{,}6 \times 15 = 9$ %.
:::

:::carte ref=K09/1 kp=HF-301.C3:attribution lire=prop-attribution titre="Ce que le gérant a donné"
Retire la part du marché.
:::

:::manipuler modele=fonction famille=affine m=0.4 p=4 x=0 x_min=-20 x_max=20 x_pas=1 y_min=-6 y_max=14 sans=formule masquer=racines ref=K11 kp=HF-301.C3:attribution nom_x="Bourse" nom_y="fonds" unite_x=% unite_y=% titre="Jusqu'où tient-il ?"
Fais varier la Bourse.
--- apres ---
À Bourse immobile, le fonds gagne 4 % : c'est la hauteur de la droite en zéro. La pente, elle, est son bêta.
:::

:::piege ref=K12 kp=HF-301.C3:attribution confiance=oui titre="Une année à fêter"
Le champagne est déjà ouvert.
--- apres ---
Avant d'applaudir un résultat, demande deux nombres : le bêta du fonds, et ce qu'a fait la Bourse.
:::

:::carte ref=K13 kp=HF-301.C3:attribution titre="Un mauvais mois"
Cette fois, le fonds a perdu.
:::

:::recap refs=P2,K09/2 kp=HF-301.C3:attribution titre="La part du talent"
:::

## Une action contre une autre {#S4}

:::predire ref=K14 kp=HF-301.C3:paire figure=paire titre="Deux constructeurs"
A en trait plein, B en pointillé.
--- apres ---
On l'appelle *pair trade*. Elle ne dit pas si les voitures se vendront bien, seulement laquelle des deux s'en sortira mieux.
:::

:::carte ref=K15/1 kp=HF-301.C3:paire lire=def-paire titre="Seul l'écart compte"
Les deux actions ont monté.
:::

:::estompe ref=K16 kp=HF-301.C3:paire montrer=0 titre="Le secteur s'effondre"
**L'idée** : une jambe perd, l'autre gagne.
--- etape but="A, achetée" ---
$-8$ % : 800 € perdus.
--- etape but="B, vendue" ---
$-15$ % : 1 500 € gagnés.
--- etape but="La paire" ---
$1\,500 - 800 = 700$ €.
:::

:::carte ref=K17 kp=HF-301.C3:paire titre="Pourquoi se ressembler ?"
Une banque contre un éleveur de poulets : mauvaise paire.
:::

:::classer ref=K18 kp=HF-301.C3:paire titre="Trois nouvelles"
Commun aux deux, ou propre à une seule ?
:::

:::piege ref=K19/1 kp=HF-301.C3:paire confiance=oui titre="Le coup de téléphone"
Un lundi, à 7 heures.
--- apres ---
Aucune analyse des comptes n'annonce une offre de rachat. On s'en protège par la taille : jamais une vente trop grosse.
:::

:::recap refs=P3,K15/2 kp=HF-301.C3:paire titre="Tout baisse"
:::

## Quelle taille ? {#S5}

:::exemple ref=K20/1 kp=HF-301.C3:taille pourquoi_apres=1 titre="Partir de la perte"
Tu acceptes de perdre 2 % du capital. L'action peut chuter de 50 %.
--- etape but="Poser la question" ---
Quel poids, fois 50 %, donne 2 % ?
--- etape but="Diviser" ---
$2 \div 0{,}50 = 4$ % du capital.
:::

:::manipuler modele=fonction famille=affine m=0.4 p=-10 x=60 x_min=0 x_max=100 x_pas=5 y_min=-12 y_max=34 sans=formule masquer=racines ref=K22 kp=HF-301.C3:taille nom_x="idées justes" nom_y="gain moyen" unite_y=% titre="Combien d'idées justes ?"
Descends depuis 60 idées justes sur 100.
--- apres ---
Avec des gains et des pertes de même taille, il en faudrait 50.
:::

:::estompe ref=K23 kp=HF-301.C3:taille montrer=0 titre="Le bilan d'un gérant"
**L'idée** : tout ajouter, puis diviser par 100.
--- etape but="Les gains" ---
$45 \times 12 = 540$.
--- etape but="Les pertes" ---
$55 \times 6 = 330$.
--- etape but="La moyenne" ---
$210 \div 100 = 2{,}1$ % par idée.
:::

:::carte ref=K24 kp=HF-301.C3:taille lire=prop-taille titre="Souvent tort, toujours riche"
Un carnet de notes qui ferait honte à l'école.
:::

:::carte ref=K25/1 kp=HF-301.C3:taille titre="Le pari qui enfle"
Une vente qui tourne mal.
:::

:::recap refs=P4,K21/1 kp=HF-301.C3:taille titre="Taille et moyenne"
:::

## Les paris que tu n'as pas vus {#S6}

:::predire ref=K26 kp=HF-301.C3:foule titre="Dix fonds, une idée"
Les entreprises, elles, vont très bien.
--- apres ---
On parle de position **encombrée**, *crowded* en anglais.
:::

:::carte ref=K28 kp=HF-301.C3:foule titre="La contagion"
Quatre moments, quelques heures.
:::

:::carte ref=K27/1 kp=HF-301.C3:foule lire=def-foule titre="Combien de temps pour sortir ?"
Vendre trop vite fait chuter le cours que l'on veut vendre.
:::

:::piege ref=K29 kp=HF-301.C3:foule confiance=oui titre="Vingt idées, ou une ?"
Chaque choix, pris seul, avait une bonne raison.
--- apres ---
On compare toujours les deux camps comme deux portefeuilles : qu'ont-ils en commun, qu'est-ce qui les oppose ?
:::

:::carte ref=K30/1 kp=HF-301.C3:foule titre="Le mois où tout le monde fuit"
Le bêta était nul. Le résultat, non.
:::

:::recap refs=P5,K27/2 kp=HF-301.C3:foule titre="Sortir"
:::

## Comme un quant {#S7}

:::carte ref=K31 kp=HF-301.C3:attribution titre="Le rapport du trimestre"
Tout le chapitre, en trois nombres.
:::

:::carte ref=K32/1 kp=HF-301.C3:attribution titre="Le talent des ventes"
La Bourse montait. Ces actions ont baissé.
:::

:::carte ref=K34 kp=HF-301.C3:attribution titre="Où est son talent ?"
Tu le conseilles, tu as ses chiffres.
:::

:::carte ref=K33 kp=HF-301.C3:these titre="Dix secondes pour convaincre"
Le recruteur attend, stylo levé.
:::

:::recap refs=K20/2,K21/2 kp=HF-301.C3:taille titre="Une idée, une taille"
:::
