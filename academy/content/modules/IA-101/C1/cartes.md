## Rien que du vrai {#S1}

:::mission ref=K01 kp=IA-101.C1:mot_suivant retour=S4 figure=lectures titre="Cinq phrases, toutes vraies"
Voici tout ce qu'il a lu.
--- apres ---
Tu les as comptées : **24 phrases fausses sur 30**, à partir de cinq phrases vraies. Devant une phrase bien tournée, une seule question compte : d'où vient-elle ?
:::

:::predire ref=K02 kp=IA-101.C1:fluide_faux titre="312 voix, le 14 mars"
Le ton est sûr, le chiffre est net.
--- apres ---
Une IA écrit un nombre faux aussi facilement qu'un nombre vrai. **Pourquoi ?** C'est ce que tu vas construire.
:::

## Compter les suites {#S2}

:::estompe ref=K03 kp=IA-101.C1:mot_suivant montrer=0 titre="Après « est »"
**L'idée** : regarder ce qui suivait, et combien de fois.
--- etape but="Tout compter" ---
Chaque lecture compte pour une.
--- etape but="« la »" ---
Une part, pas un nombre.
--- etape but="« une »" ---
Le reste.
:::

:::exemple ref=K04/2 kp=IA-101.C1:mot_suivant pourquoi_apres=1 titre="Taux fixe ou variable ?"
12 fois « fixe », 48 fois « variable ».
--- etape but="Toutes les lectures" ---
$12 + 48 = 60$.
--- etape but="La part de « fixe »" ---
$12 \div 60 = 20$ %.
:::

:::carte ref=K05 kp=IA-101.C1:mot_suivant lire=def-boucle titre="La boucle"
Cinq gestes, toujours dans le même ordre.
:::

:::carte ref=K06 kp=IA-101.C1:mot_suivant titre="Et les vrais modèles ?"
Bien plus grands, mais le même geste.
:::

:::piege ref=K07 kp=IA-101.C1:mot_suivant confiance=oui titre="Un mot jamais lu"
Il connaît cinq villes. Pas celle-ci.
--- apres ---
Sait-il au moins que Berlin est une ville ? Non. Un vrai modèle s'en sort mieux : il rapproche les mots qui apparaissent dans des **phrases semblables**.
:::

:::recap refs=P1,K08/1 kp=IA-101.C1:mot_suivant titre="Une part de lectures"
:::

## Choisir ou tirer au sort {#S3}

:::estompe ref=K09 kp=IA-101.C1:tirage montrer=0 figure=chances titre="Le marché…"
**L'idée** : les chances sont connues. Reste à s'en servir.
--- etape but="Toujours le premier" ---
Aucun hasard.
--- etape but="Un tirage" ---
Chaque mot sort selon sa part.
--- etape but="Le reste" ---
Deux mots à compter.
:::

:::carte ref=K10 kp=IA-101.C1:tirage lire=def-temperature titre="La température"
Un seul bouton pour doser le hasard.
:::

:::classer ref=K11 kp=IA-101.C1:tirage titre="Basse ou haute ?"
Combien de bonnes réponses existe-t-il ?
:::

:::manipuler ref=K12 kp=IA-101.C1:tirage modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=10 x_pas=1 niveau=512 y_min=0 y_max=1100 nom_x="mots écrits" nom_y="phrases possibles" lettre=t sans=formule masquer=antecedent titre="Deux suites à chaque mot"
Un mot de plus, et tout se dédouble.
:::

:::piege ref=K13 kp=IA-101.C1:tirage confiance=oui titre="Deux réponses, une question"
Tu n'as pas changé une virgule.
--- apres ---
Deux réponses qui se contredisent, à quoi cela sert-il ? C'est un **signal de doute gratuit**. Attention : deux réponses identiques ne prouvent rien.
:::

:::recap refs=P2,K14/1 kp=IA-101.C1:tirage titre="Deux conversations"
:::

## Fluide et faux {#S4}

:::estompe ref=K15 kp=IA-101.C1:fluide_faux montrer=0 figure=arbre titre="Milan, capitale ?"
**L'idée** : partir de 30 phrases et les suivre à chaque carrefour.
--- etape but="Premier carrefour" ---
60 % des 30.
--- etape but="Deuxième carrefour" ---
Deux tiers de ce qui reste.
--- etape but="Dernier carrefour" ---
La moitié.
:::

:::carte ref=K16 kp=IA-101.C1:fluide_faux titre="Le compte des fausses"
L'autre branche a son mot à dire.
:::

:::predire ref=K17 kp=IA-101.C1:fluide_faux titre="Le coupable"
Aucune mauvaise lecture. Aucune panne.
--- apres ---
Même avec des lectures sans erreur, une partie des phrases nouvelles est fausse. Des chercheurs l'ont montré pour les **vrais modèles** aussi.
:::

:::classer ref=K18 kp=IA-101.C1:fluide_faux titre="Où se méfier ?"
Demande-toi combien de textes en parlent.
:::

:::piege ref=K19 kp=IA-101.C1:fluide_faux confiance=oui titre="Tu es sûr ?"
La question la plus naturelle du monde.
--- apres ---
Alors, comment vérifier ? En **sortant de la conversation** : un document, un calcul refait, une personne qui connaît le sujet.
:::

:::recap refs=P3,K28/1 kp=IA-101.C1:fluide_faux titre="Ton propre taux d'erreur"
:::

## Le risque s'accumule {#S5}

:::estompe ref=K20 kp=IA-101.C1:cumul montrer=0 titre="Trois affirmations"
**L'idée** : tout doit être juste en même temps.
--- etape but="Les deux premières" ---
90 % de 90 %.
--- etape but="Les trois" ---
Encore 90 %.
--- etape but="Au moins une erreur" ---
Tout ce qui reste.
:::

:::exemple ref=K24/3 kp=IA-101.C1:cumul pourquoi_apres=1 titre="Deux affirmations à 70 %"
Une erreur, ou deux : on compte les deux cas.
--- etape but="Tout est juste" ---
70 % de 70 %, soit 49 %.
--- etape but="Au moins une erreur" ---
$100 - 49 = 51$ %.
:::

:::carte ref=K21 kp=IA-101.C1:cumul titre="Dix affirmations"
Une demi-page, à peine.
:::

:::carte ref=K22 kp=IA-101.C1:cumul titre="Cinq lignes ou cinq pages"
Le même soin, la même IA.
:::

:::piege ref=K23 kp=IA-101.C1:cumul confiance=oui titre="Dix étapes à 95 %"
95 %, cela semble presque sûr.
--- apres ---
Que faire d'une longue chaîne ? Placer un contrôle **au milieu**, pas seulement à la fin.
:::

:::carte ref=K25 kp=IA-101.C1:cumul titre="Relire sans tout relire"
Ton temps est compté.
:::

:::recap refs=P4,K24/1 kp=IA-101.C1:cumul titre="Au moins une erreur"
:::

## Comme en entretien {#S6}

:::predire ref=K29 kp=IA-101.C1:mot_suivant titre="Une phrase, pas deux"
Ton interlocuteur n'est pas informaticien.
--- apres ---
Une définition courte, puis sa conséquence : « donc une phrase bien écrite peut être fausse, et **je vérifie** ».
:::

:::carte ref=K30 kp=IA-101.C1:fluide_faux titre="La consigne magique"
On te le dira souvent.
:::

:::carte ref=K26 kp=IA-101.C1:tirage titre="Le client mécontent"
Lundi, une réponse. Mardi, une autre.
:::

:::piege ref=K27 kp=IA-101.C1:cumul confiance=oui titre="Dix sur dix"
Un collègue enthousiaste, un petit test.
--- apres ---
Combien d'essais, alors ? Dix réponses ne disent presque rien. Avec **cent**, tu commences à mesurer.
:::

:::recap refs=K14/2,K14/3 kp=IA-101.C1:tirage titre="Deux fois la même réponse"
:::
