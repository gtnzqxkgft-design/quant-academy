## Une erreur en cinq secondes {#S1}

:::mission ref=K01 kp=IA-101.C4:reperer retour=S4 figure=hausse titre="De 40 à 50 millions"
Aucun document, aucun moteur de recherche. Seulement la phrase.
--- apres ---
Beaucoup d'erreurs se voient **sans rien ouvrir** : défaire un calcul, ajouter des parts, revenir au point de départ.
:::

:::predire ref=K02 kp=IA-101.C4:moindre_cout titre="Dix minutes, vingt affirmations"
Tu ne pourras pas tout contrôler.
--- apres ---
Comment savoir laquelle coûte le plus ? Deux nombres suffisent : **la chance** qu'elle soit fausse, et **le prix** de l'erreur.
:::

## Repérer ce qui peut être faux {#S2}

:::estompe ref=K03 kp=IA-101.C4:reperer montrer=0 titre="Les faits et les jolies phrases"
**L'idée** : une affirmation se vérifie si un document pourrait dire « oui » ou « non ».
--- etape but="Les faits" ---
Cherche les dates et les nombres.
--- etape but="Les opinions" ---
Cherche les compliments.
--- etape but="Le tri utile" ---
De laquelle vas-tu te servir ?
:::

:::classer ref=K04 kp=IA-101.C4:reperer titre="Calcul, fait ou avis ?"
Chaque type a sa vérification.
:::

:::exemple ref=K06/2 kp=IA-101.C4:reperer pourquoi_apres=1 titre="Ce qui reste sans preuve"
25 affirmations, 16 sources ouvertes.
--- etape but="Sans source ouverte" ---
$25 - 16 = 9$.
--- etape but="En part" ---
$9 \div 25 = 36$ %.
:::

:::carte ref=K05 kp=IA-101.C4:reperer titre="Page 212"
Tu fais ce que presque personne ne fait : tu ouvres le document.
:::

:::piege ref=K07 kp=IA-101.C4:reperer confiance=oui titre="47,3 %, exactement"
Un chiffre avec une virgule, cela inspire confiance.
--- apres ---
Quelle question poser devant un chiffre précis ? **« Mesuré par qui, quand, sur combien ? »** Sans réponse, il ne vaut pas plus qu'un chiffre rond.
:::

:::recap refs=P1,K06/1 kp=IA-101.C4:reperer titre="Avec ou sans preuve"
:::

## Vérifier au moindre coût {#S3}

:::estompe ref=K08 kp=IA-101.C4:moindre_cout montrer=0 titre="Fréquente ou grave ?"
**L'idée** : une erreur pèse sa chance multipliée par son prix.
--- etape but="L'erreur A" ---
Une fois sur dix.
--- etape but="L'erreur B" ---
Une fois sur cent.
--- etape but="La comparaison" ---
Combien de fois A dans B ?
:::

:::exemple ref=K09/2 kp=IA-101.C4:moindre_cout pourquoi_apres=1 titre="25 € de vérification"
2 chances sur 100, une erreur à 4 000 €.
--- etape but="L'erreur moyenne" ---
$2 \times 4000 \div 100 = 80$ €.
--- etape but="Le gain" ---
$80 - 25 = 55$ € en moyenne.
:::

:::carte ref=K11 kp=IA-101.C4:moindre_cout figure=echelle titre="L'échelle des vérifications"
Du moins cher au plus cher.
:::

:::carte ref=K10 kp=IA-101.C4:moindre_cout titre="La loi de janvier"
Trois chemins, un seul va à la source.
:::

:::piege ref=K12 kp=IA-101.C4:moindre_cout confiance=oui titre="Trois IA d'accord"
Le même chiffre, trois fois.
--- apres ---
Comment obtenir un second avis **indépendant** ? Une source d'un autre type : un document officiel, un calcul, une personne.
:::

:::recap refs=P2,K09/1 kp=IA-101.C4:moindre_cout titre="Ce que vérifier rapporte"
:::

## Recalculer autrement {#S4}

:::estompe ref=K14 kp=IA-101.C4:recalculer montrer=0 titre="La remise et la TVA"
**L'idée** : une étape à la fois, avec le bon prix de départ.
--- etape but="La remise" ---
Il reste 85 %.
--- etape but="La TVA" ---
Sur le prix remisé.
--- etape but="Le total" ---
Les deux ensemble.
:::

:::carte ref=K15 kp=IA-101.C4:recalculer titre="Une division suspecte"
Défais l'opération au lieu de la relire.
:::

:::exemple ref=K16/2 kp=IA-101.C4:recalculer pourquoi_apres=1 titre="De 80 à 128"
Une hausse annoncée sans calcul.
--- etape but="L'écart" ---
$128 - 80 = 48$.
--- etape but="Rapporté au départ" ---
$48 \div 80 = 60$ %.
:::

:::manipuler ref=K17 kp=IA-101.C4:recalculer modele=fonction famille=affine m=30 p=20 x=0 x_min=0 x_max=10 x_pas=1 niveau=200 y_min=0 y_max=340 nom_x="mois" nom_y="payé (€)" sans=formule,racines masquer=antecedent titre="« Environ sept mois »"
L'IA a répondu vite. Contrôle sur la droite.
:::

:::piege ref=K18 kp=IA-101.C4:recalculer confiance=oui titre="Huit voitures"
48 divisé par 6, tu peux refaire le calcul.
--- apres ---
Que faut-il relire en plus du calcul ? **L'hypothèse.** « 6 par voiture » : qui l'a dit, toi ou l'IA ?
:::

:::recap refs=P3,K16/1 kp=IA-101.C4:recalculer titre="Refaire, puis comparer"
:::

## Contrôler un échantillon {#S5}

:::estompe ref=K20 kp=IA-101.C4:echantillon montrer=0 figure=tirage titre="Mille factures"
**L'idée** : quelques lignes au hasard parlent pour toutes.
--- etape but="Dans l'échantillon" ---
Une part, en %.
--- etape but="Dans le fichier" ---
La même part, sur 1 000.
--- etape but="Ce qui reste" ---
Sur les factures non relues.
:::

:::carte ref=K21 kp=IA-101.C4:echantillon titre="Lesquelles relire ?"
Le choix compte autant que le nombre.
:::

:::predire ref=K23 kp=IA-101.C4:echantillon titre="Zéro erreur sur cinquante"
Une bonne nouvelle, assurément.
--- apres ---
Que peut-on dire, alors ? « Le taux d'erreur est **probablement faible**. » Jamais « il est nul ».
:::

:::exemple ref=K22/3 kp=IA-101.C4:echantillon pourquoi_apres=1 titre="900 lignes"
60 lignes relues, 3 erreurs.
--- etape but="La part" ---
$3 \div 60 = 5$ %.
--- etape but="Dans tout le fichier" ---
5 % de 900, soit 45.
:::

:::estompe ref=K24 kp=IA-101.C4:echantillon montrer=0 titre="Combien de lignes relire ?"
**L'idée** : calculer la chance de ne rien voir.
--- etape but="Deux lignes propres" ---
90 % de 90 %.
--- etape but="Au moins une erreur" ---
Tout le reste.
--- etape but="Vingt lignes" ---
$0{,}9$ multiplié vingt fois par lui-même.
:::

:::recap refs=P4,K22/1 kp=IA-101.C4:echantillon titre="De l'échantillon au fichier"
:::

## Comme en entretien {#S6}

:::predire ref=K26 kp=IA-101.C4:echantillon titre="Vérifier le travail d'une IA"
La question tombera, dans presque tous les métiers.
--- apres ---
Ajoute un chiffre à toi : **combien** de réponses contrôlées, **combien** d'erreurs trouvées.
:::

:::carte ref=K28 kp=IA-101.C4:recalculer titre="Quatre parts"
42, 31, 24 et 12.
:::

:::carte ref=K29 kp=IA-101.C4:reperer titre="Cinq minutes, deux pages"
Le premier geste décide du reste.
:::

:::carte ref=K27 kp=IA-101.C4:echantillon titre="Ton nom en bas"
Un chiffre faux est parti chez le client.
:::

:::piege ref=K25 kp=IA-101.C4:echantillon confiance=oui titre="Huit erreurs sur cinquante"
Le fichier part demain matin.
--- apres ---
Et s'il est trop tard pour relancer ? Dis-le : **« 16 % d'erreurs mesurées, à relire avant usage »**. Un défaut annoncé coûte moins qu'un défaut découvert.
:::

:::travail duree=35 titre="Prends-la en défaut"
Demande à une IA un texte d'une page sur un sujet que tu connais bien, avec des chiffres et trois sources. Contrôle tout, avec l'échelle : relire, recalculer, ouvrir la source.
--- grille ---
- Toutes les affirmations vérifiables sont surlignées.
- Chaque calcul a été refait.
- Les trois sources ont été ouvertes, ou déclarées introuvables.
- Le nombre d'erreurs et le temps passé sont notés.
- Une phrase dit si le texte est utilisable, et pour quoi.
--- apres ---
Refais l'exercice sur un sujet que tu connais mal. Tu verras combien d'erreurs te seraient passées sous le nez.
:::

:::recap refs=K30/1,K30/2 kp=IA-101.C4:echantillon titre="Le travail à prévoir"
:::
