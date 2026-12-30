## Le même code, un autre monde {#S1}

:::mission ref=K01 kp=QUANT-603.C1:humeur retour=S2 figure=humeurs titre="Six mois gagnés, trois semaines perdues"
Tu relis ton code dix fois. Il est juste.
--- apres ---
Un marché a des **régimes** : des périodes où il bouge selon les mêmes règles. Puis elles changent.
:::

:::predire ref=K02 kp=QUANT-603.C1:humeur titre="Tu n'as rien touché"
La même position, un marché plus nerveux.
--- apres ---
Ton risque dépend du **régime**, même quand ta position ne bouge pas.
:::

## Deux humeurs {#S2}

:::estompe ref=K03 kp=QUANT-603.C1:humeur montrer=0 titre="Mars, octobre"
**L'idée** : oublier le sens, garder la taille.
--- etape but="Mars" ---
Additionne quatre tailles, divise par quatre.
--- etape but="Octobre" ---
Même calcul.
--- etape but="Comparer" ---
Combien de mars dans octobre ?
:::

:::carte ref=K04 kp=QUANT-603.C1:humeur titre="Mesurer l'agitation"
Une hausse et une baisse comptent autant.
:::

:::carte ref=K27 kp=QUANT-603.C1:humeur titre="Une moyenne, deux mondes"
Pèse chaque humeur par le temps qu'elle dure.
:::

:::piege ref=K05 kp=QUANT-603.C1:humeur confiance=oui titre="Vingt jours de baisse"
Tu regardes ton compte fondre.
--- apres ---
Un marché qui baisse est-il agité ? Pas toujours : la **direction** et l'**agitation** se mesurent à part.
:::

:::recap refs=P1,K07/1 kp=QUANT-603.C1:humeur titre="Du jour à l'année"
:::

## Tracer une ligne {#S3}

:::predire ref=K06 kp=QUANT-603.C1:seuil titre="Au-dessus, en dessous"
La règle la plus simple du monde.
--- apres ---
Un régime défini par une mesure s'appelle un régime **observé** : pas de doute, juste une ligne.
:::

:::carte ref=K08 kp=QUANT-603.C1:seuil titre="Étiqueter un historique"
Un 0 ou un 1 par jour.
:::

:::manipuler ref=K11 kp=QUANT-603.C1:seuil modele=fonction famille=affine m=1000 p=0 x=0 x_min=0 x_max=3 x_pas=0.1 y_min=0 y_max=3000 nom_x="mouvement (%)" nom_y="perte (€)" niveau=1500 sans=formule,racines masquer=antecedent titre="Ta ligne à toi"
Où cela devient-il trop ?
:::

:::carte ref=K22 kp=QUANT-603.C1:seuil lire=def-methode titre="Dans quel ordre ?"
Où ranges-tu les gains ?
:::

:::piege ref=K10 kp=QUANT-603.C1:seuil confiance=oui titre="La meilleure des cinquante"
Elle aurait doublé ton capital.
--- apres ---
La ligne la plus rentable du passé est-elle la bonne ? Rarement : elle a surtout eu de la chance.
:::

:::recap refs=P2,K09/1 kp=QUANT-603.C1:seuil titre="La part du temps"
:::

## Le voyant qui clignote {#S4}

:::predire ref=K12 kp=QUANT-603.C1:clignote titre="Pile sur la ligne"
La volatilité hésite. Ton voyant aussi.
--- apres ---
Près d'une ligne unique, le moindre souffle fait changer d'avis.
:::

:::estompe ref=K13 kp=QUANT-603.C1:clignote montrer=0 titre="Le prix d'hésiter"
**L'idée** : chaque changement d'avis se paie.
--- etape but="Une fois" ---
Un millième de 50 000.
--- etape but="Une semaine" ---
Quatre changements.
--- etape but="Une année" ---
Cinquante semaines.
:::

:::carte ref=K14 kp=QUANT-603.C1:clignote figure=lignes titre="Deux lignes au lieu d'une"
Monter ne suffit pas, il faut monter **beaucoup**.
:::

:::piege ref=K17 kp=QUANT-603.C1:clignote confiance=oui titre="Au milieu"
Ni en haut, ni en bas.
--- apres ---
Le même nombre donne-t-il toujours le même régime ? Avec deux lignes, non : le voyant se **souvient**.
:::

:::carte ref=K24 kp=QUANT-603.C1:clignote titre="Compter les séjours"
Un régime qui dure un jour est-il un régime ?
:::

:::recap refs=P3,K15/1 kp=QUANT-603.C1:clignote titre="Après les frais"
:::

## L'humeur cachée {#S5}

:::predire ref=K18 kp=QUANT-603.C1:cache titre="Un indice, pas une preuve"
Tu ne vois que le prix.
--- apres ---
On ne voit pas l'humeur du marché. On voit ses effets, et on **estime**.
:::

:::estompe ref=K19 kp=QUANT-603.C1:cache montrer=0 titre="Mille jours, un indice"
**L'idée** : compter tous les jours qui ressemblent à aujourd'hui.
--- etape but="Côté calme" ---
Rares, mais les jours calmes sont nombreux.
--- etape but="Côté agité" ---
Fréquents, mais ces jours sont peu nombreux.
--- etape but="La part" ---
Les agités, parmi les deux.
:::

:::carte ref=K20 kp=QUANT-603.C1:cache titre="L'indice en code"
Avant, l'indice, après.
:::

:::exemple ref=K28/3 kp=QUANT-603.C1:cache pourquoi_apres=1 titre="Dix-huit sur vingt-quatre"
Gros mouvements passés : 18 en régime agité, 6 en régime calme.
--- etape but="Tous les cas" ---
$18 + 6 = 24$.
--- etape but="La part agitée" ---
$18 \div 24 = 75$ %.
:::

:::classer ref=K16 kp=QUANT-603.C1:cache titre="Mesurer, estimer, prédire"
Trois phrases, trois métiers.
:::

:::piege ref=K21 kp=QUANT-603.C1:cache confiance=oui titre="75 %, et pourtant"
La journée a été plate.
--- apres ---
Une probabilité se juge-t-elle sur un jour ? Non : sur des centaines, en comptant.
:::

:::recap refs=P4,K28/1 kp=QUANT-603.C1:cache titre="Ce que vaut un indice"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-603.C1:humeur titre="« Dans tous les marchés ? »"
Une question piège, très fréquente.
:::

:::carte ref=K29 kp=QUANT-603.C1:clignote titre="Trop loin, l'une de l'autre"
Et si l'on exagère le remède ?
:::

:::carte ref=K23 kp=QUANT-603.C1:clignote titre="Onze jours"
Combien de temps restes-tu dans la tempête ?
:::

:::carte ref=K26 kp=QUANT-603.C1:cache titre="Oui, non, ou 62 %"
Deux outils, deux réponses.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-603.C1:seuil titre="Une ligne qui te ressemble"
:::
