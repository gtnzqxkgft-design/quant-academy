## La recette {#S1}

:::mission ref=K01 kp=IA-502.C3:refaire retour=S2 titre="La recette"
Tu as repris deux fois du gâteau.
--- apres ---
**Un score sans sa recette est une opinion.** Un bon rapport donne les questions, les versions, la commande, la marge et les échecs. N'importe qui peut le refaire, et c'est pour cela qu'on te croit.
:::

:::predire ref=K02 kp=IA-502.C3:echecs titre="Les deux garagistes"
Même voiture, même prix.
--- apres ---
**Montrer un défaut prouve que l'on a cherché.** Dans ton rapport, les échecs sont à côté du score, avec leur cause.
:::

## Que l'on peut refaire {#S2}

:::carte ref=K04 kp=IA-502.C3:refaire titre="Pour un inconnu"
Il a ton dépôt, et vingt minutes.
:::

:::exemple ref=K03/3 kp=IA-502.C3:refaire pourquoi_apres=1 titre="Annoncé, puis relancé"
Annoncé : 76 %. Relancé : 75, 70 et 74 %.
--- etape but="La moyenne" ---
$(75 + 70 + 74) / 3 = 73$.
--- etape but="L'écart" ---
3 points de trop. Le rapport avait gardé le meilleur passage. Avec un modèle, deux essais identiques ne donnent pas toujours le même score : écris la moyenne, et le nombre de passages.
:::

:::carte ref=K05 kp=IA-502.C3:refaire titre="Le modèle a changé"
Même nom, mêmes prix, autres réponses.
:::

:::classer ref=K06 kp=IA-502.C3:refaire titre="Publier, ou pas ?"
Trois fichiers, avant de rendre le dépôt public.
:::

:::carte ref=K07 kp=IA-502.C3:refaire titre="L'ordre du rapport"
La page est blanche, l'essai n'a pas commencé.
:::

:::piege ref=K08 kp=IA-502.C3:refaire confiance=oui titre="« Fais-moi confiance »"
Il est sincère, et il a bien travaillé.
--- apres ---
Et si ta relance donne 84 ? **Alors vous cherchez ensemble ce qui diffère.** C'est presque toujours une version ou un réglage oublié, et le rapport y gagne une ligne.
:::

:::recap refs=P1,K03/1 kp=IA-502.C3:refaire titre="La recette"
:::

## Un score et sa marge {#S3}

:::carte ref=K10 kp=IA-502.C3:marge lire=def-marge titre="« À 8 points près »"
Trois mots que l'on saute en lisant.
:::

:::exemple ref=K09/3 kp=IA-502.C3:marge pourquoi_apres=1 titre="La marge de tête"
625 questions.
--- etape but="La racine" ---
$\sqrt{625} = 25$.
--- etape but="La marge" ---
$1/25 = 4\,\%$. C'est la règle à retenir pour un entretien : cent questions, dix points. Quatre cents, cinq points.
:::

:::estompe ref=K11 kp=IA-502.C3:marge montrer=2 titre="La marge, en code"
**L'idée** : le doute dépend du score, et du nombre de questions.
--- etape but="Le score" ---
Une part, entre 0 et 1.
--- etape but="Ce qui va sous la racine" ---
Le score, son complément, et le nombre de questions.
--- etape but="La marge" ---
La racine, puis des points.
:::

:::estompe ref=K12 kp=IA-502.C3:marge montrer=0 titre="Diviser le doute par deux"
**L'idée** : le doute baisse comme la racine du nombre de questions.
--- etape but="L'écart type" ---
Sous la racine, puis la racine.
--- etape but="La marge" ---
Deux fois plus large.
--- etape but="Le prix" ---
Que faut-il mettre sous la racine ?
:::

:::manipuler modele=fonction famille=trinome ref=K15 kp=IA-502.C3:marge titre="Où le doute est-il le plus grand ?" a=-1 b=1 c=0 x=0.2 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=0.3 nom_x="score" nom_y="doute" sans=racines,delta,formule masquer=sommet
Déplace le score. Où la courbe est-elle la plus haute ?
--- apres ---
**Un système moyen est plus difficile à mesurer qu'un très bon.** À 95 %, cent questions donnent quatre points de marge. À 50 %, dix points.
:::

:::carte ref=K13 kp=IA-502.C3:marge titre="81 contre 78"
La réunion attend un gagnant.
:::

:::piege ref=K14 kp=IA-502.C3:marge confiance=oui titre="« 83,47 % »"
Deux chiffres après la virgule, et beaucoup d'assurance.
--- apres ---
D'où vient ce 83,47 ? **De 101 divisé par 121.** Une question de plus réussie, et l'on passe à 84,30. La seconde décimale ne mesure rien.
:::

:::recap refs=P2,K09/1 kp=IA-502.C3:marge titre="La marge"
:::

## Montrer les échecs {#S4}

:::carte ref=K17 kp=IA-502.C3:echecs titre="Et les dix-huit autres ?"
Le rapport est presque fini. Il manque un paragraphe.
:::

:::exemple ref=K16/3 kp=IA-502.C3:echecs pourquoi_apres=1 titre="La première cause"
50 échecs, dont 32 où la bonne page n'a pas été trouvée.
--- etape but="La part" ---
$32 / 50 = 64\,\%$.
--- etape but="La décision" ---
Deux échecs sur trois viennent de la recherche. Le prochain mois de travail est décidé, et personne n'a eu besoin de donner son avis.
:::

:::classer ref=K18 kp=IA-502.C3:echecs titre="Quelle pièce ?"
Trois réponses fausses, trois journaux ouverts.
:::

:::carte ref=K19 kp=IA-502.C3:echecs titre="Réparer la moitié"
Les tableaux seront mieux lus. Pas tous.
:::

:::carte ref=K20 kp=IA-502.C3:echecs titre="Même score, autres erreurs"
82 % tous les deux. Et pourtant.
:::

:::piege ref=K21 kp=IA-502.C3:echecs confiance=oui titre="« Il va fuir »"
Le rapport part demain matin.
--- apres ---
Comment l'écrire ? **La limite, puis le geste.** « Les tableaux sont mal lus une fois sur trois : pour eux, la page est montrée à côté de la réponse. »
:::

:::recap refs=P3,K16/1 kp=IA-502.C3:echecs titre="Les échecs"
:::

## Comparer sans tricher {#S5}

:::carte ref=K23 kp=IA-502.C3:comparer titre="82, et alors ?"
Le chiffre est seul au milieu de la page.
:::

:::exemple ref=K25/3 kp=IA-502.C3:comparer pourquoi_apres=1 titre="Gagnées, perdues"
400 questions. 50 gagnées, 18 perdues.
--- etape but="Le solde" ---
$50 - 18 = 32$ questions.
--- etape but="En points" ---
$32 / 400 = 8\,\%$. Va lire les 18 perdues : une nouvelle version casse presque toujours quelque chose qui marchait.
:::

:::carte ref=K22 kp=IA-502.C3:comparer titre="La chance du meilleur"
Aucune ne vaut mieux que l'ancienne. Mais on ne le sait pas.
:::

:::classer ref=K24 kp=IA-502.C3:comparer titre="Après avoir vu le score"
Trois idées, le soir de l'essai.
:::

:::piege ref=K26 kp=IA-502.C3:comparer confiance=oui titre="« La meilleure des vingt »"
Trois semaines d'essais, et un beau chiffre.
--- apres ---
Que dire si elle retombe à 81 ? **« 81 % sur des questions neuves, après vingt versions essayées. »** Cette phrase vaut plus que 86, parce qu'elle tiendra.
:::

:::recap refs=P4,K25/1 kp=IA-502.C3:comparer titre="La comparaison"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-502.C3:refaire titre="« Je peux refaire ? »"
Elle a ouvert son ordinateur.
--- apres ---
Essaie avant l'entretien : **un dossier vide, ta propre notice, et rien d'autre.** Ce qui manque apparaît en cinq minutes.
:::

:::predire ref=K28 kp=IA-502.C3:marge titre="« Vous en êtes sûrs ? »"
Un sourcil se lève.
--- apres ---
La marge, puis **ce qu'il faudrait pour la réduire** : tu montres que tu connais le prix de la certitude.
:::

:::carte ref=K29 kp=IA-502.C3:echecs titre="« Une réponse fausse, s'il vous plaît »"
Ce n'est pas un piège. C'est la meilleure question de l'heure.
:::

:::carte ref=K30 kp=IA-502.C3:comparer titre="« Et la solution simple ? »"
Il connaît bien les vieilles méthodes.
:::

:::recap refs=K09/2,K25/2 kp=IA-502.C3:marge titre="Avant de partir"
:::
