## La note ne monte plus {#S1}

:::mission ref=K01 kp=IA-404.C2:coince retour=S4 titre="Livrer ce soir ?"
La courbe est belle : elle monte, puis devient plate. Le client attend le fichier.
--- apres ---
**Monter à chaque tour ne dit pas où l'on arrive.** Sur les points 0, 2, 10, 12, 100 et 102, trois cloches de largeur 1 finissent à une log-vraisemblance d'environ −63,7 depuis un départ, et −15,1 depuis un autre. Aucun des deux essais n'a reculé. Seule la comparaison les sépare.
:::

:::predire ref=K02 kp=IA-404.C2:monter titre="La planche sous la courbe"
Tu ne vois pas la courbe. Tu vois seulement la planche.
--- apres ---
**Trois faits suffisent : la planche touche, tu montes, elle reste dessous.** Tout l'algorithme espérance-maximisation tient dans cette image. La courbe est la vraisemblance, trop compliquée. La planche est une borne, facile à maximiser.
:::

## Une borne sous la courbe {#S2}

:::predire ref=K04 kp=IA-404.C2:borne titre="Avant ou après le logarithme ?"
Deux nombres, deux façons de calculer.
--- apres ---
**La moyenne des logarithmes ne dépasse pas le logarithme de la moyenne.** C'est l'inégalité de Jensen, pour le logarithme. Elle vient de sa courbure : il monte de moins en moins vite.
:::

:::exemple ref=K03/3 kp=IA-404.C2:borne pourquoi_apres=1 titre="La borne d'un point"
Chances : 0,32 avec A, 0,02 avec B. Un partage moitié-moitié.
--- etape but="Les rapports chance / part" ---
$0{,}32 / 0{,}5 = 0{,}64$ et $0{,}02 / 0{,}5 = 0{,}04$. Leur moyenne vaut 0,34 : c'est la vraisemblance.
--- etape but="La racine du produit" ---
$\sqrt{0{,}64 \times 0{,}04} = 0{,}16$, sous 0,34. Son logarithme, noté $B$, est la moyenne des deux logarithmes : c'est la borne de la **log**-vraisemblance.
:::

:::carte ref=K07 kp=IA-404.C2:borne lire=prop-jensen titre="Quand l'écart disparaît"
La borne est souvent trop basse. Pas dans tous les cas.
:::

:::estompe ref=K05 kp=IA-404.C2:borne montrer=0 titre="Faire toucher la borne"
**L'idée** : choisir les parts pour que les deux rapports soient égaux.
--- etape but="La courbe" ---
Le point vient de A ou de B.
--- etape but="Le partage" ---
La chance de A, sur le total.
--- etape but="Un rapport" ---
Sa chance, divisée par sa part.
--- etape but="Le contact" ---
Que donne la moyenne de deux logarithmes égaux ?
:::

:::carte ref=K06 kp=IA-404.C2:borne lire=def-borne titre="La borne B, en code"
On passe aux logarithmes : les produits deviennent des sommes.
:::

:::piege ref=K08 kp=IA-404.C2:borne confiance=oui titre="« Seulement si le partage est bon »"
La phrase est dite avec assurance, au tableau.
--- apres ---
À quoi sert un mauvais partage ? **Il donne quand même une borne vraie.** Quand le bon partage est trop dur à calculer, on peut donc travailler avec un partage approché.
:::

:::recap refs=P1,K03/1 kp=IA-404.C2:borne titre="La borne"
:::

## Une marche qui ne descend pas {#S3}

:::carte ref=K09 kp=IA-404.C2:monter titre="Un tour complet"
Cinq gestes, puis on recommence.
:::

:::exemple ref=K10/3 kp=IA-404.C2:monter pourquoi_apres=1 titre="Deux sacs, un poids"
20 tirages, dont 18 rouges.
--- etape but="Ce que chaque couleur apporte à A" ---
Rouges : $18 \times 0{,}75 = 13{,}5$. Bleues : $2 \times 0{,}25 = 0{,}5$.
--- etape but="Le nouveau poids" ---
$14 / 20 = 0{,}7$. On partait de 0,5. On n'arrive pas au but en un tour : les parts viennent d'être calculées avec l'ancien poids.
:::

:::estompe ref=K11 kp=IA-404.C2:monter montrer=0 titre="La preuve, pas à pas"
**L'idée** : trois comparaisons, mises bout à bout.
--- etape but="Le contact" ---
Où est la borne après la devinette ?
--- etape but="La montée" ---
Que donne un maximum ?
--- etape but="La courbe au-dessus" ---
De quel côté reste-t-elle ?
--- etape but="Le gain" ---
Même départ. Et l'arrivée ?
:::

:::carte ref=K12 kp=IA-404.C2:monter titre="Deviner, corriger, en code"
Le poids entre. Un poids un peu meilleur sort.
:::

:::carte ref=K13 kp=IA-404.C2:monter titre="De combien a-t-on monté ?"
La preuve dit « pas moins ». Le calcul dit combien.
:::

:::piege ref=K14 kp=IA-404.C2:monter confiance=oui titre="Une marche descendante"
La courbe montait depuis onze tours.
--- apres ---
Où chercher en premier ? **Dans les parts, puis dans la correction.** Des parts dont la somme ne vaut pas 1, ou des réglages mis à jour trop tôt, au milieu du calcul, cassent la preuve.
:::

:::recap refs=P2,K10/1 kp=IA-404.C2:monter titre="La montée"
:::

## Coincé sur un petit sommet {#S4}

:::predire ref=K15 kp=IA-404.C2:coince titre="Deux jumelles"
Deux groupes bien visibles, deux cloches au centre.
--- apres ---
**Ce qui part identique reste identique.** Aucune règle ne peut distinguer les deux cloches. Ce n'est pas un sommet, seulement un équilibre : un petit décalage peut les libérer.
:::

:::exemple ref=K16/3 kp=IA-404.C2:coince pourquoi_apres=1 titre="Un centre pour deux groupes"
5 points en 0, 5 points en 12, un centre en 6.
--- etape but="Une distance au carré" ---
$6^2 = 36$ pour chaque point.
--- etape but="Le coût" ---
$10 \times 36 = 360$. Avec un centre par groupe, il serait nul. Écarte les groupes deux fois plus : le coût est multiplié par quatre. Un mauvais arrêt peut donc être aussi mauvais qu'on veut.
:::

:::estompe ref=K17 kp=IA-404.C2:coince montrer=0 titre="Trois centres mal placés"
**L'idée** : un brouillon à la main, avant les vraies cloches.
--- etape but="Le premier centre" ---
Quels points lui sont les plus proches ?
--- etape but="Son coût" ---
Des distances, au carré.
--- etape but="Le mieux possible" ---
Un centre par groupe.
--- etape but="Le tour suivant" ---
Un centre bouge si ses points changent.
:::

:::carte ref=K18 kp=IA-404.C2:coince titre="Le blocage, avec des cloches"
Fini la version tranchée : chaque point se partage entre les trois cloches.
:::

:::manipuler modele=fonction famille=exponentielle ref=K19 kp=IA-404.C2:coince titre="Combien de départs ?" u0=100 taux=-0.5 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=100 nom_x="départs" nom_y="risque en %" niveau=12.5 sans=formule masquer=antecedent
Ajoute des départs. Où le risque passe-t-il sous le trait ?
--- apres ---
**Le risque est multiplié à chaque départ.** Si un départ échoue 99 fois sur 100, il en faut environ 300 pour passer sous 5 %. Mieux vaut alors choisir de bons départs que d'en ajouter.
:::

:::carte ref=K20 kp=IA-404.C2:coince titre="« Il manque des données »"
Il propose de doubler le budget de collecte.
:::

:::piege ref=K21 kp=IA-404.C2:coince confiance=oui titre="L'article et son relecteur"
Le théorème et la remarque semblent se contredire.
--- apres ---
Que faire en pratique ? **Regarder les données, choisir des départs écartés, puis en comparer plusieurs.** L'article ajoute un avertissement : au hasard, le risque d'échec tend vers 1 quand le nombre de groupes augmente.
:::

:::recap refs=P3,K16/1 kp=IA-404.C2:coince titre="Le blocage"
:::

## Ce que la montée garantit {#S5}

:::predire ref=K22 kp=IA-404.C2:garantie titre="Sous le plafond"
Tour après tour, elle gagne un peu.
--- apres ---
**La note se stabilise. Les réglages, c'est une autre question.** Plusieurs réglages différents peuvent donner la même note. Savoir que la note a une limite ne dit donc pas, à lui seul, que les réglages en ont une.
:::

:::exemple ref=K23/3 kp=IA-404.C2:garantie pourquoi_apres=1 titre="Un petit gain qui dure"
Dernier gain : 0,02. Facteur : 0,99.
--- etape but="Le prochain gain" ---
$0{,}02 \times 0{,}99 = 0{,}0198$.
--- etape but="Tous les gains à venir" ---
$0{,}0198 / 0{,}01 = 1{,}98$. Il reste 99 fois le dernier gain. S'arrêter parce que « ça ne bouge presque plus » serait une erreur ici.
:::

:::carte ref=K24 kp=IA-404.C2:garantie titre="Une cloche très étroite"
Une cloche garde la même aire quand elle rétrécit.
:::

:::carte ref=K25 kp=IA-404.C2:garantie titre="Le plafond disparaît"
Une suite qui monte a une limite, si elle est bornée. L'est-elle ?
:::

:::piege ref=K26 kp=IA-404.C2:garantie confiance=oui titre="« L'article était faux »"
Il a lu cela dans un résumé.
--- apres ---
Quelle question poser devant une erreur publiée ? **« Quel énoncé tombe, et lesquels tiennent sans lui ? »** Ici, tu peux refaire la preuve de la montée toi-même, en trois inégalités.
:::

:::recap refs=P4,K23/1 kp=IA-404.C2:garantie titre="Les garanties"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C2:borne titre="« Pourquoi ce détour ? »"
Elle a écrit le logarithme d'une somme au tableau.
--- apres ---
Pour raisonner, pars de la formule : **avec la borne, le logarithme passe à l'intérieur de la somme.** Le logarithme d'une cloche est un polynôme du second degré, dont le maximum se calcule à la main.
:::

:::predire ref=K28 kp=IA-404.C2:monter titre="« En deux phrases »"
Il a posé son stylo, et il écoute.
--- apres ---
Dessine en parlant : **une courbe, une borne dessous, un point de contact.** Puis écris la chaîne $L(\theta_1) \geq B(\theta_1) \geq B(\theta_0) = L(\theta_0)$, et nomme la raison de chaque signe.
:::

:::carte ref=K29 kp=IA-404.C2:coince titre="« Il est coincé ? »"
Une seule courbe, plate, sur l'écran.
:::

:::carte ref=K30 kp=IA-404.C2:garantie titre="« Et vous arrêtez quand ? »"
La question paraît facile.
:::

:::recap refs=K10/2,K23/2 kp=IA-404.C2:monter titre="Avant de partir"
:::
