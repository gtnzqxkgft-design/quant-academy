## Douze nombres, une seule idée {#S1}

:::mission ref=K01 kp=PORT-301.C5:implicites retour=S6 figure=pont titre="L'optimiseur est exigeant"
Il veut tout savoir. Tu ne sais qu'une chose.
--- apres ---
Deux chercheurs, Black et Litterman, ont proposé un point de départ : ce que le **marché** suppose déjà.
:::

:::predire ref=K02/1 kp=PORT-301.C5:implicites titre="Lire dans son portefeuille"
Personne ne te dit ce qu'il pense. Tu vois ce qu'il achète.
--- apres ---
Un portefeuille trahit une opinion : le rendement qui le justifierait.
:::

## Ce que le marché suppose {#S2}

:::carte ref=K03 kp=PORT-301.C5:implicites lire=prop-implicite titre="Le calcul à l'envers"
Des parts vers les rendements.
:::

:::exemple ref=K06/1 kp=PORT-301.C5:implicites pourquoi_apres=1 titre="Un seul produit"
Sensibilité 0,04, prudence 3.
--- etape but="Le produit" ---
$3 \times 0{,}04 = 0{,}12$.
--- etape but="En pour cent" ---
12 % de plus que l'argent sans risque.
:::

:::estompe ref=K04 kp=PORT-301.C5:implicites montrer=0 titre="Deux actifs, un marché"
**L'idée** : matrice fois parts, puis fois la prudence.
--- etape but="La sensibilité de A" ---
Une ligne de la matrice.
--- etape but="Le rendement de A" ---
Fois la prudence.
--- etape but="Le rendement de B" ---
La seconde ligne.
:::

:::piege ref=K05 kp=PORT-301.C5:implicites confiance=oui titre="Le petit et le gros"
Même volatilité, tailles très différentes.
--- apres ---
Le rendement implicite dépend du risque ajouté **au marché**, pas du risque de l'actif tout seul.
:::

:::recap refs=P1,K10/1 kp=PORT-301.C5:implicites titre="Ce qui est déjà dans les prix"
:::

## Écrire une opinion {#S3}

:::classer ref=K08 kp=PORT-301.C5:vues titre="Est-ce une vue ?"
Trois phrases entendues en réunion.
:::

:::predire ref=K11 kp=PORT-301.C5:vues titre="Un point de mieux"
Le marché en attend trois.
--- apres ---
Une vue ne compte que par sa **différence** avec le marché.
:::

:::carte ref=K09 kp=PORT-301.C5:vues lire=def-vue titre="Écrire la vue avec des poids"
Trois actifs, deux concernés.
:::

:::recap refs=P2,K12/1 kp=PORT-301.C5:vues titre="La surprise"
:::

## Mélanger marché et opinion {#S4}

:::predire ref=K13 kp=PORT-301.C5:melange titre="À moitié convaincu"
Six pour cent, ou dix ?
--- apres ---
Le modèle fait une **moyenne pondérée**. Le poids de ta vue est ta confiance.
:::

:::exemple ref=K14/1 kp=PORT-301.C5:melange pourquoi_apres=1 titre="Une partie du chemin"
Marché 5 %, vue 11 %, confiance de 50 %.
--- etape but="Le chemin entier" ---
$11 - 5 = 6$ points.
--- etape but="La partie parcourue" ---
$0{,}5 \times 6 = 3$ points.
--- etape but="L'arrivée" ---
$5 + 3 = 8$ %.
:::

:::estompe ref=K16 kp=PORT-301.C5:melange montrer=0 titre="D'où vient la confiance ?"
**L'idée** : comparer deux incertitudes.
--- etape but="La confiance" ---
L'incertitude du marché, sur la somme.
--- etape but="Le rendement corrigé" ---
Une partie du chemin.
--- etape but="Une vue plus précise" ---
Le même calcul, avec un autre poids.
:::

:::piege ref=K18 kp=PORT-301.C5:melange confiance=oui titre="Tu n'as rien dit sur C"
Son rendement a pourtant changé.
--- apres ---
Les covariances font circuler ton opinion vers les actifs **liés**.
:::

:::recap refs=P3,K15/1,K19/1 kp=PORT-301.C5:melange titre="Poids et propagation"
:::

## L'effet sur les parts {#S5}

:::predire ref=K20 kp=PORT-301.C5:effet titre="Rien à déclarer"
Aucune idée cette semaine.
--- apres ---
C'est la grande force du modèle : le silence ne coûte rien.
:::

:::manipuler modele=fonction famille=affine m=12.5 p=0 x=8 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=150 niveau=125 sans=racines masquer=antecedent nom_x="rendement (%)" nom_y="poids (%)" ref=K31 kp=PORT-301.C5:effet titre="Du rendement au poids"
À 8 %, tu copies le marché : 100 %.
:::

:::carte ref=K21 kp=PORT-301.C5:effet titre="Deux points de plus"
Le même actif, calculé à la main.
:::

:::piege ref=K22 kp=PORT-301.C5:effet confiance=oui titre="Qui bouge ?"
Une seule phrase, deux actifs.
--- apres ---
Sans autre règle, le portefeuille final est **le marché plus tes paris**.
:::

:::recap refs=P4,K23/1 kp=PORT-301.C5:effet titre="Le marché, plus ton pari"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=PORT-301.C5:effet titre="Tout le modèle"
Cinq gestes, dans l'ordre.
:::

:::carte ref=K25 kp=PORT-301.C5:effet titre="Sûr de lui"
Il ne doute jamais.
:::

:::carte ref=K26 kp=PORT-301.C5:effet titre="Mesurer sa confiance"
Un nombre qu'il faut mériter.
:::

:::carte ref=K07 kp=PORT-301.C5:implicites titre="Pourquoi partir du marché ?"
Ton collègue préfère les moyennes passées.
:::

:::carte ref=K27 kp=PORT-301.C5:effet titre="Le marché, c'est quoi ?"
La question qui dérange.
:::

:::recap refs=K28/1,K29/1,K30/1 kp=PORT-301.C5:melange titre="Tout ensemble"
:::
