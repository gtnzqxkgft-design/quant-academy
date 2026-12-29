## Juge et partie {#S1}

:::mission ref=K01 kp=PORT-302.C6:limites retour=S6 titre="Un an sans alerte"
Le gérant prend les risques, et les surveille.
--- apres ---
Celui qui prend un risque ne doit pas être le seul à le mesurer. Un fonds s'organise autour de cette idée.
:::

:::predire ref=K02/1 kp=PORT-302.C6:limites titre="Une phrase, un montant"
La règle la plus simple d'un fonds.
--- apres ---
Une **limite** transforme une bonne intention en nombre. On sait alors tout de suite si elle est respectée.
:::

## Fixer des limites {#S2}

:::exemple ref=K03/1 kp=PORT-302.C6:limites pourquoi_apres=1 titre="Combien de place reste-t-il ?"
VaR de 24 k€, limite de 30 k€.
--- etape but="Comparer" ---
$24 \div 30 = 0{,}8$.
--- etape but="Lire" ---
La limite est utilisée à 80 %. Il reste 6 k€ de marge.
:::

:::classer ref=K04 kp=PORT-302.C6:limites titre="Trois portes à fermer"
Un danger, une limite.
:::

:::manipuler modele=fonction famille=affine m=0.04 p=30 x=0 x_min=0 x_max=800 x_pas=50 y_min=0 y_max=70 niveau=50 sans=racines masquer=antecedent nom_x="achat (k€)" nom_y="VaR (k€)" ref=K31 kp=PORT-302.C6:limites titre="Acheter jusqu'à la limite"
Chaque achat ajoute un peu de VaR.
:::

:::piege ref=K06 kp=PORT-302.C6:limites confiance=oui titre="Une seule limite"
Un petit gain, tous les jours.
--- apres ---
Chaque mesure a un angle mort. On combine donc quelques limites **différentes**.
:::

:::carte ref=K05 kp=PORT-302.C6:limites lire=def-limite titre="Dix fois trop large"
Une limite que personne n'a jamais vue de près.
:::

:::recap refs=P1,K07/1 kp=PORT-302.C6:limites titre="Montant et marge"
:::

## Traiter un dépassement {#S3}

:::predire ref=K08 kp=PORT-302.C6:depassement titre="Je n'ai rien fait"
Le prix a monté tout seul.
--- apres ---
**Actif** : le gérant a acheté trop. **Passif** : le marché a bougé. Les deux se signalent.
:::

:::estompe ref=K12 kp=PORT-302.C6:depassement montrer=0 titre="Remplir la fiche"
**L'idée** : dire de combien on dépasse, et comment on revient.
--- etape but="L'écart" ---
La VaR, moins la limite.
--- etape but="Sa taille" ---
En proportion de la limite.
--- etape but="Le remède" ---
La contribution donne l'effet d'une vente.
:::

:::piege ref=K11 kp=PORT-302.C6:depassement confiance=oui titre="Une faute qui rapporte"
Deux cent mille euros de gain.
--- apres ---
Un gain n'efface pas un dépassement. La règle s'applique dans les deux cas.
:::

:::carte ref=K10 kp=PORT-302.C6:depassement lire=def-procedure titre="La marche à suivre"
Cinq gestes, écrits à l'avance.
:::

:::recap refs=P2,K13/1 kp=PORT-302.C6:depassement titre="Écart et seuil"
:::

## Séparer les rôles {#S4}

:::predire ref=K14 kp=PORT-302.C6:roles titre="Qui le paie ?"
Une question d'argent, et de courage.
--- apres ---
Le contrôle est **indépendant** quand il peut dire non sans rien craindre.
:::

:::classer ref=K15 kp=PORT-302.C6:roles titre="Trois rôles"
Prendre, mesurer, décider de la règle.
:::

:::piege ref=K16 kp=PORT-302.C6:roles confiance=oui titre="« Fais-moi confiance »"
C'est la vedette de la maison.
--- apres ---
Plus la personne est forte, plus le chemin d'alerte doit être clair.
:::

:::carte ref=K17 kp=PORT-302.C6:roles lire=def-separation titre="Trois personnes en tout"
Pas assez de monde pour deux équipes.
:::

:::recap refs=P3,K18/1 kp=PORT-302.C6:roles titre="Le pouvoir de changer"
:::

## Rendre compte {#S5}

:::predire ref=K20 kp=PORT-302.C6:rapport titre="Cinq minutes"
Le directeur marche déjà vers la salle.
--- apres ---
Un rapport de risque sert à **décider**. On met d'abord ce qui ne va pas.
:::

:::classer ref=K21 kp=PORT-302.C6:rapport figure=jauge titre="Trois lignes du rapport"
La jauge a deux repères.
:::

:::estompe ref=K22 kp=PORT-302.C6:rapport montrer=0 titre="Trouver ce qui ne va pas"
**L'idée** : comparer chaque mesure à sa propre limite.
--- etape but="La VaR" ---
Une part de la limite.
--- etape but="Le levier" ---
Les positions, comparées au capital.
--- etape but="La plus grosse ligne" ---
Une part du capital.
:::

:::piege ref=K23 kp=PORT-302.C6:rapport confiance=oui titre="Quarante de moins"
La courbe descend, tout le monde sourit.
--- apres ---
Avant d'annoncer une bonne nouvelle, cherche sa cause.
:::

:::recap refs=P4,K24/1 kp=PORT-302.C6:rapport titre="Utilisation et évolution"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PORT-302.C6:limites titre="Écrire la règle"
Trois phrases sur ton bureau.
:::

:::carte ref=K19 kp=PORT-302.C6:roles titre="D'où viennent les prix ?"
Un contrôle, et ses données.
:::

:::carte ref=K27 kp=PORT-302.C6:roles titre="La prime du gérant"
Pile il gagne, face quelqu'un d'autre perd.
:::

:::carte ref=K28 kp=PORT-302.C6:depassement titre="Une limite en caoutchouc"
Le comité est arrangeant.
:::

:::recap refs=K26/1,K30/1,K29/1 kp=PORT-302.C6:limites titre="Fixer et combiner"
:::
