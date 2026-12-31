## « Dis-moi quoi faire » {#S1}

:::mission ref=K01 kp=LOG-301.C1:variables retour=S2 titre="Deux dépôts, trois magasins"
Il est sept heures. Les camions chauffent. Ton responsable attend une réponse, et tu n'as encore que des phrases.
--- apres ---
**Un ordinateur ne comprend pas « livrer au mieux ».** Il comprend des nombres à choisir, des limites et un total à réduire. Traduire l'un dans l'autre s'appelle **modéliser**. C'est la partie que le programme ne fera pas à ta place, et celle où se cachent presque toutes les erreurs.
:::

:::predire ref=K02 kp=LOG-301.C1:contraintes titre="Le plan gratuit"
Le calcul a pris un centième de seconde. La réponse est la moins chère du monde.
--- apres ---
**Un programme obéit à la lettre.** Il cherche la faille dans tes phrases, sans aucune malice. Chaque réponse étrange te montre une ligne que tu as oubliée.
:::

## Nommer ce que l'on décide {#S2}

:::estompe ref=K03 kp=LOG-301.C1:variables montrer=0 titre="Compter les décisions"
**L'idée** : un nombre par case du tableau que tu devrais remplir.
--- etape but="Fabriquer" ---
Les produits en lignes, les semaines en colonnes.
--- etape but="Garder" ---
Un second tableau, de la même taille.
--- etape but="Deux équipes" ---
Lequel des deux tableaux est dédoublé ?
:::

:::piege ref=K04 kp=LOG-301.C1:variables confiance=oui titre="Le tarif qui bouge"
Il regarde le prix du carburant depuis ce matin. Il a changé deux fois.
--- apres ---
**Choisir ou subir.** Écris deux listes avant de commencer : ce que je décide, ce que l'on me donne. Une donnée incertaine reste une donnée. On apprendra plus tard à s'en protéger.
:::

:::exemple ref=K05/3 kp=LOG-301.C1:variables pourquoi_apres=1 titre="Deux cents nombres"
4 dépôts, 10 magasins, 5 produits.
--- etape but="Un produit" ---
$4 \times 10 = 40$ routes.
--- etape but="Cinq produits" ---
$40 \times 5 = 200$ quantités par semaine. À la main, personne ne remplit ce tableau au mieux. On copie celui de la semaine dernière, et l'on corrige. C'est souvent là que dort l'argent.
:::

:::carte ref=K06 kp=LOG-301.C1:variables lire=def-variable titre="Une étiquette complète"
Trois collègues ont écrit la leur au tableau.
:::

:::predire ref=K07 kp=LOG-301.C1:variables titre="Une demi-palette"
La réponse a une virgule. La palette, elle, n'en a pas.
--- apres ---
**On commence par accepter les virgules.** Le calcul est alors très rapide. Ensuite, on regarde si elles gênent. Souvent, pour de grandes quantités, elles ne gênent pas.
:::

:::carte ref=K08 kp=LOG-301.C1:variables titre="Une entreprise entière"
Un tableau de cette taille ne tiendrait sur aucun mur.
:::

:::recap refs=P1,K05/1 kp=LOG-301.C1:variables titre="Combien de routes ?"
:::

## Écrire ce qui est interdit {#S3}

:::carte ref=K09 kp=LOG-301.C1:contraintes lire=def-contrainte titre="Quarante palettes, trois routes"
Le même quai, trois camions. Le stock, lui, ne se dédouble pas.
:::

:::classer ref=K10 kp=LOG-301.C1:contraintes titre="Au plus, au moins, exactement"
Trois phrases entendues ce matin. Chacune cache un signe.
:::

:::piege ref=K11 kp=LOG-301.C1:contraintes confiance=oui titre="La ligne du stock"
Elle est dans tous les modèles de production. Elle tient en une ligne, et on la rate souvent.
--- apres ---
**Essaie toujours une formule avec trois petits nombres.** Cela prend dix secondes. Cette ligne du stock est celle qui relie un jour au suivant : sans elle, il n'y a pas de plan, seulement des journées.
:::

:::exemple ref=K12/3 kp=LOG-301.C1:contraintes pourquoi_apres=1 titre="Une journée d'entrepôt"
50 le matin, 15 fabriqués, 45 vendus.
--- etape but="Ce qui est disponible" ---
$50 + 15 = 65$.
--- etape but="Ce qui reste" ---
$65 - 45 = 20$. Ce 20 devient le stock du matin de demain. Le programme n'a besoin que de cette phrase, répétée pour chaque jour, et d'une seconde : « le stock n'est jamais négatif ».
:::

:::carte ref=K13 kp=LOG-301.C1:contraintes titre="Le juge"
Une fonction qui ne cherche rien. Elle regarde un plan, et répond oui ou non.
:::

:::predire ref=K14 kp=LOG-301.C1:contraintes titre="« Aucune solution »"
Deux mots, en rouge. Le réflexe est de croire que l'on a mal programmé.
--- apres ---
**« Impossible » est une information.** Il manque dix palettes, et il fallait le savoir lundi, pas vendredi. En donnant un prix au manque, on laisse le programme dire **qui** attendra.
:::

:::recap refs=P2,K12/1 kp=LOG-301.C1:contraintes titre="Ce qui reste au dépôt"
:::

## Dire ce que l'on veut {#S4}

:::predire ref=K15 kp=LOG-301.C1:objectif titre="La bonne affaire"
Une économie de 40 % en une nuit de calcul. Avant de la fêter, tu lis le plan.
--- apres ---
**Ce qui n'est pas écrit ne compte pour rien.** Le programme sacrifie sans hésiter tout ce que l'objectif ne mentionne pas : le délai, la fatigue, la qualité. À toi d'en dresser la liste.
:::

:::estompe ref=K16 kp=LOG-301.C1:objectif montrer=0 titre="Le prix d'un plan"
**L'idée** : une ligne par route utilisée, et l'on additionne.
--- etape but="Au départ de Nord" ---
Deux routes.
--- etape but="Au départ de Sud" ---
Deux routes aussi.
--- etape but="Le tout" ---
C'est le nombre que le programme cherchera à réduire.
:::

:::exemple ref=K17/3 kp=LOG-301.C1:objectif pourquoi_apres=1 titre="Le prix du manque"
80 palettes livrées à 3 €. Il en manque 5, à 12 € chacune.
--- etape but="Livrer" ---
$80 \times 3 = 240$ €.
--- etape but="Ne pas livrer" ---
$5 \times 12 = 60$ €. En tout, 300 €. À 12 €, manquer coûte quatre fois le transport : le programme évitera. À 2 €, il ne livrerait plus personne.
:::

:::manipuler ref=K18 kp=LOG-301.C1:objectif modele=fonction famille=affine m=4 p=30 x=2 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=120 niveau=70 nom_x="palettes" nom_y="coût en euros" sans=formule masquer=antecedent titre="Le départ se paie"
Charge le camion, palette par palette. Regarde où commence la droite.
:::

:::carte ref=K19 kp=LOG-301.C1:objectif lire=def-objectif titre="Dans quel ordre ?"
Une feuille blanche, un crayon, et l'envie de commencer par la fin.
:::

:::piege ref=K20 kp=LOG-301.C1:objectif confiance=oui titre="Cinq mille douze"
Deux bonnes intentions, une seule somme.
--- apres ---
**Toute addition fixe un prix.** Celui qui l'écrit a décidé, parfois sans le savoir. Un bon modèle met ce prix sur la première page, pour que la bonne personne en discute.
:::

:::recap refs=P3,K17/1 kp=LOG-301.C1:objectif titre="Livrer, ou manquer"
:::

## Douter de sa réponse {#S5}

:::predire ref=K21 kp=LOG-301.C1:verifier titre="La première réponse"
Il s'affiche enfin. Il est beau, il est précis, et il est peut-être faux.
--- apres ---
**Le passé est le meilleur banc d'essai.** Il est gratuit, il est vrai, et sa facture est dans un classeur.
:::

:::estompe ref=K22 kp=LOG-301.C1:verifier montrer=0 titre="Retrouver la facture"
**L'idée** : le modèle ne cherche rien cette fois. Il calcule seulement le prix d'un plan déjà fait.
--- etape but="Le prix du plan" ---
Quatre routes.
--- etape but="Contre la facture" ---
Une simple différence.
--- etape but="Et le nouveau plan ?" ---
Celui de la section précédente.
:::

:::carte ref=K23 kp=LOG-301.C1:verifier titre="Des heures et des euros"
Tu ne connais pas cet atelier. Tu connais les unités.
:::

:::exemple ref=K24/3 kp=LOG-301.C1:verifier pourquoi_apres=1 titre="Impossible de faire mieux que…"
Magasin 1 : 40 palettes, à 3 ou 4 €. Magasin 2 : 25 palettes, à 5 ou 9 €.
--- etape but="Le plus favorable" ---
$40 \times 3 + 25 \times 5 = 245$ €.
--- etape but="S'en servir" ---
Ton plan coûte 250 € ? Il est à 2 % du plancher : passe à autre chose. Il coûte 340 € ? Il faut chercher. Un plancher se calcule en une minute, et il dit combien d'heures cela vaut d'y passer.
:::

:::piege ref=K25 kp=LOG-301.C1:verifier confiance=oui titre="Quatorze heures, quai fermé"
Le chauffeur a pris son manteau. Il attend devant la porte.
--- apres ---
**La personne qui exécute le plan en sait plus que lui.** Une objection du terrain est une contrainte gratuite. Note-la, remercie, et ajoute-la.
:::

:::carte ref=K26 kp=LOG-301.C1:verifier titre="La réparer pour de bon"
Deux façons de régler le problème. L'une dure une journée.
:::

:::recap refs=P4,K24/1 kp=LOG-301.C1:verifier titre="Le plancher"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-301.C1:variables titre="« Une variable ? »"
La question paraît facile. Elle sépare ceux qui ont lu de ceux qui ont fait.
--- apres ---
**Donne tout de suite un exemple complet**, avec l'unité et la durée. Il prouve que tu as déjà écrit un modèle.
:::

:::carte ref=K28 kp=LOG-301.C1:contraintes titre="« Aucune solution ? »"
On te décrit une panne. Ce n'en est pas une.
:::

:::piege ref=K29 kp=LOG-301.C1:objectif confiance=oui titre="« Les deux à la fois »"
Ton interlocuteur sourit. Tout le monde veut les deux.
--- apres ---
**Présente un choix, pas une réponse unique.** Trois plans, trois niveaux de service, trois coûts. La décision revient à qui en portera les conséquences.
:::

:::carte ref=K30 kp=LOG-301.C1:verifier titre="« Vous en êtes sûr ? »"
La question la plus utile que l'on puisse poser à un modèle, et à la personne qui l'a écrit.
:::

:::recap refs=K24/2 kp=LOG-301.C1:verifier titre="Encore un plancher"
:::
