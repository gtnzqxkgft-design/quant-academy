## Dix pièces de dix centimes {#S1}

:::mission ref=K01 kp=INFO-204.C4:approx retour=S2 titre="Dix pièces de dix centimes"
Un enfant sait le faire. Un ordinateur, presque.
--- apres ---
**Un nombre à virgule est presque toujours une approximation.** On compare donc avec une marge, choisie avant de voir le résultat, et assez petite pour qu'une vraie erreur se voie.
:::

:::predire ref=K02 kp=INFO-204.C4:erreur titre="Un prix de −4 €"
Une ligne du fichier a été mal collée.
--- apres ---
**Refuser fort vaut mieux que se tromper en silence.** Et un refus se teste comme un résultat : on vérifie qu'il arrive, et pour la bonne raison.
:::

## Comparer avec une marge {#S2}

:::exemple ref=K03/3 kp=INFO-204.C4:approx pourquoi_apres=1 titre="Une part du nombre"
`approx(50, rel=0.02)`.
--- etape but="La marge" ---
$50 \times 0{,}02 = 1$.
--- etape but="Les bornes" ---
De 49 à 51. Avec `rel`, la marge grandit avec le nombre : 1 € d'écart est beaucoup sur 50 €, et presque rien sur un million.
:::

:::carte ref=K05 kp=INFO-204.C4:approx titre="Presque trois dixièmes"
Deux comparaisons, un seul nombre.
:::

:::carte ref=K04 kp=INFO-204.C4:approx titre="Un pour cent de rien"
Le résultat attendu est le plus simple de tous.
:::

:::estompe ref=K07 kp=INFO-204.C4:approx montrer=2 titre="Ton propre approx"
**L'idée** : une marge relative, et un filet de sécurité près de zéro.
--- etape but="L'écart" ---
Une distance, donc jamais négative.
--- etape but="La comparaison" ---
L'écart tient-il dans la marge ?
--- etape but="La marge" ---
La plus grande des deux.
:::

:::carte ref=K06 kp=INFO-204.C4:approx titre="Quelle marge ?"
Trop petite, elle crie sans raison. Trop grande, elle se tait toujours.
:::

:::piege ref=K08 kp=INFO-204.C4:approx confiance=oui titre="« abs=5 »"
Le voyant est repassé au vert, et la réunion commence dans dix minutes.
--- apres ---
D'où peuvent venir 3 % d'écart ? **D'un coupon oublié, d'une année de trop, d'un taux mal lu.** Jamais d'un arrondi : ceux-là se comptent en milliardièmes.
:::

:::recap refs=P1,K03/1 kp=INFO-204.C4:approx titre="Une marge"
:::

## Un test, plusieurs cas {#S3}

:::exemple ref=K09/3 kp=INFO-204.C4:parametre pourquoi_apres=1 titre="Toutes les combinaisons"
Quatre taux, six durées.
--- etape but="Croiser" ---
Chaque taux est essayé avec six durées.
--- etape but="Compter" ---
$4 \times 6 = 24$ essais, et une seule fonction à écrire. La table des cas devient la vraie documentation de ta fonction.
:::

:::classer ref=K10 kp=INFO-204.C4:parametre titre="Que nous apprend-il ?"
Un cas de plus n'est pas toujours une information de plus.
:::

:::carte ref=K12 kp=INFO-204.C4:parametre lire=def-parametre titre="Le troisième cas"
Le deuxième vient d'échouer.
:::

:::carte ref=K11 kp=INFO-204.C4:parametre titre="Une table de cas"
Des entrées, des réponses, une boucle.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=INFO-204.C4:parametre titre="La patience d'une équipe" m=0.2 p=0 x=10 x_min=0 x_max=80 x_pas=5 y_min=0 y_max=16 nom_x="cas" nom_y="durée, s" niveau=10 sans=formule,racines masquer=antecedent
Ajoute des cas. Quand atteins-tu dix secondes ?
--- apres ---
**Un test que l'on ne lance plus ne protège plus rien.** Garde les cas rapides pour chaque changement, et les cas lents pour la nuit.
:::

:::piege ref=K14 kp=INFO-204.C4:parametre confiance=oui titre="« Trente cas »"
Trente lignes vertes, bien alignées.
--- apres ---
Quels bords essayer pour un taux ? **0, négatif, −100 %, et une valeur absurde comme 5.** Quatre cas en disent plus que trente au milieu.
:::

:::recap refs=P2,K09/1 kp=INFO-204.C4:parametre titre="Plusieurs cas"
:::

## Attendre une erreur {#S4}

:::exemple ref=K15/3 kp=INFO-204.C4:erreur pourquoi_apres=1 titre="Le silence coûte cher"
Un taux écrit 3 au lieu de 0,03, sur 50 €.
--- etape but="Ce que l'on voulait" ---
$50 \times 1{,}03 = 51{,}50$ €.
--- etape but="Ce que l'on obtient" ---
$50 \times (1 + 3) = 200$ €. Quatre fois la somme, sans un mot. Une seule ligne au début de la fonction l'aurait arrêté.
:::

:::carte ref=K17 kp=INFO-204.C4:erreur titre="L'erreur attendue"
Le programme tombe. Exactement où tu l'attendais.
:::

:::carte ref=K18 kp=INFO-204.C4:erreur titre="Rien ne se passe"
Le test guettait une erreur. Silence.
:::

:::carte ref=K16 kp=INFO-204.C4:erreur titre="Pour la bonne raison ?"
Refuser, oui. Mais pas par accident.
:::

:::classer ref=K20 kp=INFO-204.C4:erreur titre="Répondre, ou refuser ?"
Une fonction polie sait dire non.
:::

:::carte ref=K19 kp=INFO-204.C4:erreur titre="Deux refus possibles"
La même erreur, deux causes.
:::

:::piege ref=K21 kp=INFO-204.C4:erreur confiance=oui titre="« Le test passe »"
Deux lignes bien rangées sous le `with`.
--- apres ---
Où mettre la préparation, alors ? **Avant le `with`.** Si elle échoue, le test tombe avec sa vraie erreur, et tu le sais tout de suite.
:::

:::recap refs=P3,K15/1 kp=INFO-204.C4:erreur titre="Une erreur attendue"
:::

## Lire un échec {#S5}

:::exemple ref=K22/3 kp=INFO-204.C4:lire pourquoi_apres=1 titre="Le bilan"
« 5 failed, 45 passed ».
--- etape but="Le total" ---
$5 + 45 = 50$ tests.
--- etape but="La part" ---
$45 / 50 = 90$ %. Commence par le premier échec : souvent, les autres en sont la conséquence.
:::

:::carte ref=K23 kp=INFO-204.C4:lire titre="Deux lignes rouges"
Tout est là, à condition de savoir de quel côté regarder.
:::

:::estompe ref=K24 kp=INFO-204.C4:lire montrer=0 titre="Mener l'enquête"
**L'idée** : les deux nombres racontent ce que la fonction a vraiment fait.
--- etape but="L'obtenu" ---
Le nombre de gauche.
--- etape but="L'histoire" ---
Quel calcul donne ce nombre ?
--- etape but="La piste" ---
Quelle ligne produit ce calcul ?
:::

:::carte ref=K25 kp=INFO-204.C4:lire titre="Un long rapport"
Huit cents lignes. Tu en veux trois.
:::

:::piege ref=K26 kp=INFO-204.C4:lire confiance=oui titre="« C'est vert »"
Une ligne changée, et tout le monde est content.
--- apres ---
Quand a-t-on le droit de changer la valeur attendue ? **Quand la règle elle-même a changé**, par exemple un nouveau taux de frais. On l'écrit alors dans le message du commit.
:::

:::recap refs=P4,K22/1 kp=INFO-204.C4:lire titre="Un échec"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-204.C4:parametre titre="« Le prix d'une option »"
Il te tend un feutre. Tu n'as pas d'ordinateur.
--- apres ---
Donne un cas limite précis : « avec une volatilité presque nulle, l'option vaut l'écart entre l'action et le prix d'exercice, ou zéro ». **Un cas chiffré vaut dix principes.**
:::

:::predire ref=K28 kp=INFO-204.C4:erreur titre="« Volatilité : −0,2 »"
Le nombre est écrit au tableau. Il attend.
--- apres ---
Un bon message : « volatilité négative : −0.2 (ligne 418) ». **Celui qui le lira à deux heures du matin te remerciera.**
:::

:::carte ref=K29 kp=INFO-204.C4:lire titre="« Vous livrez ? »"
Tout est vert. La question reste sérieuse.
:::

:::carte ref=K30 kp=INFO-204.C4:approx titre="« Pourquoi pas == ? »"
Une question de deux secondes, pour savoir si tu as déjà testé un calcul.
:::

:::recap refs=K03/2,K09/2 kp=INFO-204.C4:approx titre="Avant de partir"
:::
