## L'atelier {#S1}

:::mission ref=K01 kp=IA-402.C6:bruiter retour=S2 titre="L'atelier"
Un grenier, et mille photos impeccables.
--- apres ---
**Pour apprendre à réparer, on abîme soi-même.** On garde l'original : c'est le corrigé. Les machines à images apprennent ainsi, avec du bruit. Puis on leur donne une photo qui n'est **que** du bruit, et elles réparent quand même.
:::

:::predire ref=K02 kp=IA-402.C6:guider titre="Il écoute trop bien"
Tu lui dois une réponse dans l'heure.
--- apres ---
**Suivre une phrase est un réglage.** Trop faible, le modèle l'oublie. Trop fort, il la caricature. Tu vas voir le calcul exact : il tient sur une ligne.
:::

## Noyer une image {#S2}

:::exemple ref=K03/3 kp=IA-402.C6:bruiter figure=noyer pourquoi_apres=1 titre="Un point de l'image"
Image 20, bruit 10. On garde 0,8 de l'une, on met 0,6 de l'autre.
--- etape but="L'image" ---
$0{,}8 \times 20 = 16$.
--- etape but="Le bruit" ---
$0{,}6 \times 10 = 6$. En tout, 22. On fait cela pour chaque point, avec un bruit différent à chaque fois.
:::

:::estompe ref=K04 kp=IA-402.C6:bruiter montrer=0 titre="Combien de chacun ?"
**L'idée** : ce que l'image perd, le bruit le prend.
--- etape but="L'image" ---
La racine de la part gardée.
--- etape but="Le bruit" ---
La racine de ce qui reste.
--- etape but="Au bout" ---
Que reste-t-il, quand g tombe presque à zéro ?
:::

:::carte ref=K06 kp=IA-402.C6:bruiter lire=prop-force titre="Abîmer, en code"
Une ligne pour noyer une photo.
:::

:::carte ref=K05 kp=IA-402.C6:bruiter titre="Un exercice"
Le modèle en fera des millions.
:::

:::carte ref=K07 kp=IA-402.C6:bruiter titre="Un peu, beaucoup"
De la poussière à la tempête.
:::

:::piege ref=K08 kp=IA-402.C6:bruiter confiance=oui titre="« Il colle des photos »"
On l'entend à chaque repas de famille.
--- apres ---
Quand recopie-t-il vraiment ? **Quand la même image était mille fois dans ses lectures** : une affiche, un tableau célèbre, un logo. C'est là qu'il faut faire attention.
:::

:::recap refs=P1,K03/1 kp=IA-402.C6:bruiter titre="Le bruit"
:::

## Apprendre à nettoyer {#S3}

:::carte ref=K09 kp=IA-402.C6:debruiter titre="La question posée"
Une image sale, une seule question.
:::

:::exemple ref=K10/3 kp=IA-402.C6:debruiter pourquoi_apres=1 titre="Revenir en arrière"
Valeur 2,2. Mélange 0,6 et 0,8. Bruit deviné : 2.
--- etape but="Retirer le bruit" ---
$2{,}2 - 0{,}8 \times 2 = 0{,}6$.
--- etape but="Redonner sa force" ---
$0{,}6 / 0{,}6 = 1$. Le calcul est exact. Ce qui ne l'est pas, c'est le bruit deviné. Voilà pourquoi on avance à petits pas.
:::

:::estompe ref=K12 kp=IA-402.C6:debruiter montrer=2 titre="Nettoyer, en code"
**L'idée** : défaire le mélange, dans l'ordre inverse.
--- etape but="La part du bruit" ---
Le bruit deviné, réduit comme au départ.
--- etape but="L'arrondi" ---
Trois chiffres suffisent.
--- etape but="L'image" ---
Que faut-il retirer, puis par quoi diviser ?
:::

:::carte ref=K11 kp=IA-402.C6:debruiter titre="Créer"
Il n'y a jamais eu de photo au départ.
:::

:::carte ref=K14 kp=IA-402.C6:debruiter titre="Pourquoi pas d'un coup ?"
Un écran de neige. « Et maintenant, dessine. »
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-402.C6:debruiter titre="Trois secondes, pas plus" m=0.1 p=0.5 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=4.5 nom_x="étapes" nom_y="secondes" niveau=3 sans=formule,racines masquer=antecedent
Ajoute des étapes. Où finissent les trois secondes ?
--- apres ---
**Chaque étape est un passage complet dans le modèle.** Les versions rapides ont appris à faire le même chemin en quelques pas.
:::

:::piege ref=K15 kp=IA-402.C6:debruiter confiance=oui titre="« Il est raté »"
Des mois de calcul, et la courbe reste à plat.
--- apres ---
Comment juger, alors ? **En regardant les images**, et en faisant choisir des gens sans leur dire d'où elles viennent. L'erreur seule ne dit pas si c'est beau.
:::

:::recap refs=P2,K10/1 kp=IA-402.C6:debruiter titre="Le nettoyage"
:::

## Obéir à une phrase {#S4}

:::exemple ref=K16/3 kp=IA-402.C6:guider pourquoi_apres=1 titre="Exagérer l'écart"
Sans la phrase : 4. Avec : 6. Force : 2.
--- etape but="L'effet de la phrase" ---
$6 - 4 = 2$.
--- etape but="L'exagérer" ---
$4 + 2 \times 2 = 8$. On va plus loin que ce que le modèle proposait. Une force de 1 donnerait 6, la réponse normale.
:::

:::classer ref=K13 kp=IA-402.C6:guider titre="Trois renards"
La même phrase, trois forces.
:::

:::carte ref=K18 kp=IA-402.C6:guider titre="Deux images, une phrase"
Rien n'a changé. Et pourtant.
:::

:::carte ref=K17 kp=IA-402.C6:guider titre="Travailler sur un résumé"
Près de huit cent mille nombres pour une petite image.
:::

:::carte ref=K20 kp=IA-402.C6:guider titre="BOULANGREIE"
La lumière est belle. L'enseigne, moins.
:::

:::recap refs=P3,K16/1 kp=IA-402.C6:guider titre="La phrase"
:::

## Usages et risques {#S5}

:::exemple ref=K23/3 kp=IA-402.C6:risquer pourquoi_apres=1 titre="Une alerte, et puis ?"
30 alertes justes, 90 fausses.
--- etape but="Toutes les alertes" ---
$30 + 90 = 120$.
--- etape but="Les justes" ---
$30 / 120 = 25\,\%$. Trois alertes sur quatre accusent à tort. Quand les vraies photos sont bien plus nombreuses, un bon détecteur se trompe quand même souvent.
:::

:::classer ref=K22 kp=IA-402.C6:risquer titre="Oui, non, à condition"
Ils ont besoin d'une réponse avant midi.
:::

:::carte ref=K24 kp=IA-402.C6:risquer titre="Un virement urgent"
Vendredi, dix-huit heures.
:::

:::carte ref=K25 kp=IA-402.C6:risquer titre="Vingt chirurgiens"
Tu n'as pourtant rien précisé.
:::

:::piege ref=K21 kp=IA-402.C6:risquer confiance=oui titre="« Le détecteur l'a dit »"
90 %. L'article est déjà presque écrit.
--- apres ---
Que demander à celui qui publie ? **Le fichier d'origine, et d'autres vues de la même scène.** Une vraie scène laisse presque toujours plusieurs traces.
:::

:::piege ref=K26 kp=IA-402.C6:risquer confiance=oui titre="« Elle est libre de droits »"
La campagne part à l'impression ce soir.
--- apres ---
Quel réflexe avant de publier ? **Une recherche par l'image.** Si une œuvre ou une marque lui ressemble, tu le sauras avant tes clients.
:::

:::recap refs=P4,K23/1 kp=IA-402.C6:risquer titre="Les risques"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-402.C6:bruiter titre="« Comment ça marche ? »"
Tu as trente secondes, et pas de tableau.
--- apres ---
Une image aide tout le monde : **« Comme on voit une forme dans un nuage, puis on la précise. »** Mais dis aussi que c'est un calcul, pas un rêve.
:::

:::predire ref=K28 kp=IA-402.C6:debruiter titre="« Pourquoi le bruit ? »"
Il veut savoir si tu as lu plus loin que le titre.
--- apres ---
Ajoute la formule en mots : **« L'image abîmée, moins la part de bruit, divisée par la part d'image. »** Tu l'as déjà programmée.
:::

:::carte ref=K29 kp=IA-402.C6:guider titre="« À chaque essai »"
L'équipe a déjà fait trois cents images.
:::

:::carte ref=K30 kp=IA-402.C6:risquer titre="« Quelles règles ? »"
Une page, pas dix.
:::

:::recap refs=K10/2,K16/2 kp=IA-402.C6:debruiter titre="Avant de partir"
:::
