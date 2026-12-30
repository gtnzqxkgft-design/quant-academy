## Le calcul du vendeur {#S1}

:::mission ref=K01 kp=IA-303.C2:gain retour=S2 titre="Cinq mille euros par mois"
La diapositive est belle, et la multiplication est juste.
--- apres ---
**Un gain se compte net : outil payé, vérification faite, erreurs comprises.** Tu sauras aussi à partir de quel taux d'erreur on perd, et combien de mois il faut pour se rembourser.
:::

:::predire ref=K02 kp=IA-303.C2:erreurs titre="Quatre-vingt-dix-huit sur cent"
Presque toujours juste. Est-ce assez ?
--- apres ---
La bonne note ne suffit pas : **compare le prix d'une erreur au gain d'un dossier.**
:::

## Le gain net {#S2}

:::estompe ref=K03 kp=IA-303.C2:gain montrer=0 titre="Le même outil, bien compté"
**L'idée** : des minutes, des heures, des euros, puis ce qu'on paie.
--- etape but="Le vrai gain par dossier" ---
La vérification prend du temps, elle aussi.
--- etape but="Les heures du mois" ---
Soixante minutes dans une heure.
--- etape but="Le net" ---
Le gain, moins l'outil.
:::

:::exemple ref=K04/3 kp=IA-303.C2:gain figure=net pourquoi_apres=1 titre="Quatre cents dossiers"
400 dossiers, 9 minutes chacun, 40 € l'heure, 1 000 € d'outil.
--- etape but="Le temps" ---
$400 \times 9 \div 60 = 60$ heures.
--- etape but="Le net" ---
$60 \times 40 - 1000 = 1400$ €. L'outil mange plus du tiers du gain : regarde toujours cette part.
:::

:::carte ref=K05 kp=IA-303.C2:gain titre="Vingt heures par jour"
Le chiffre est vrai. Le mot « économisées », moins.
:::

:::estompe ref=K06 kp=IA-303.C2:gain montrer=2 titre="Le net, en une fonction"
**L'idée** : ce qui entre, moins ce qui sort.
--- etape but="Les heures" ---
Déjà calculées à la ligne d'avant.
--- etape but="Leur prix" ---
Heures, fois prix de l'heure.
--- etape but="Retirer l'outil" ---
Il se paie, même les mauvais mois.
:::

:::piege ref=K07 kp=IA-303.C2:gain confiance=oui titre="Vingt euros par mois"
C'est le prix affiché, en gros, sur la page.
--- apres ---
Comment trouver les coûts cachés ? **Demande qui fera quoi le premier jour, puis chaque semaine.** Chaque prénom est un coût.
:::

:::recap refs=P1,K04/1 kp=IA-303.C2:gain titre="Le net"
:::

## Le prix des erreurs {#S3}

:::carte ref=K08 kp=IA-303.C2:erreurs titre="La facture des erreurs"
Combien d'erreurs, à quel prix ?
:::

:::exemple ref=K09/3 kp=IA-303.C2:erreurs pourquoi_apres=1 titre="Ce que la relecture laisse passer"
5 000 dossiers, 2 % d'erreurs, une relecture qui en trouve 90 %.
--- etape but="Au départ" ---
$5000 \times 0.02 = 100$ erreurs.
--- etape but="Après la relecture" ---
$100 \times 0.10 = 10$ erreurs passent. Fatigué, un relecteur en trouve moins : mesure-le sur des erreurs que tu as glissées exprès.
:::

:::carte ref=K10 kp=IA-303.C2:erreurs titre="Relire coûte plus cher"
Trois mille pour en éviter mille.
:::

:::carte ref=K11 kp=IA-303.C2:erreurs titre="Seulement les douteux"
La machine lève la main quand elle hésite.
:::

:::carte ref=K12 kp=IA-303.C2:erreurs titre="Ce qui reste à payer"
Une ligne manque, celle qui fait peur.
:::

:::piege ref=K13 kp=IA-303.C2:erreurs confiance=oui titre="« Il ne le verra pas »"
La phrase est dite très bas.
--- apres ---
Comment une erreur invisible finit-elle par coûter ? **Le jour où elle se voit, on découvre toutes les autres.** On paie alors des mois de retard, d'un coup.
:::

:::recap refs=P2,K08/2 kp=IA-303.C2:erreurs titre="Les erreurs"
:::

## Le point où l'on perd {#S4}

:::exemple ref=K14/3 kp=IA-303.C2:seuil pourquoi_apres=1 titre="Six euros contre cent cinquante"
Un dossier rapporte 6 €. Une erreur en coûte 150.
--- etape but="Cent dossiers" ---
Ils rapportent 600 €.
--- etape but="Combien d'erreurs ?" ---
$600 \div 150 = 4$. Quatre erreurs sur cent, et le gain a disparu : le seuil est à 4 %.
:::

:::estompe ref=K15 kp=IA-303.C2:seuil montrer=0 titre="De 3 à 5 %"
**L'idée** : le gain grandit avec les dossiers, le coût avec les erreurs.
--- etape but="Ce que l'on gagne" ---
Sur tous les dossiers.
--- etape but="Ce que l'on perd" ---
Trois sur cent, à cent euros.
--- etape but="Deux points de plus" ---
Refais le second calcul.
:::

:::manipuler ref=K16 kp=IA-303.C2:seuil modele=fonction famille=affine m=100 p=0 x=0 x_min=0 x_max=200 x_pas=10 y_min=0 y_max=20000 nom_x="erreurs" nom_y="coût (€)" niveau=10000 sans=formule,racines masquer=antecedent titre="Le gain est mangé"
Le trait marque ce que l'outil fait gagner. Ajoute des erreurs.
:::

:::carte ref=K17 kp=IA-303.C2:seuil titre="Quatre erreurs sur cent"
Sous le seuil, mais de combien ?
:::

:::carte ref=K18 kp=IA-303.C2:seuil titre="Ton seuil, en une ligne"
Écris-le avant l'essai, pas après.
:::

:::piege ref=K19 kp=IA-303.C2:seuil confiance=oui titre="« Nous aussi, on se trompe »"
C'est vrai, et c'est une bonne remarque.
--- apres ---
Comment comparer honnêtement ? **Donne les mêmes cent dossiers à la personne et à la machine**, sans dire qui a fait quoi.
:::

:::recap refs=P3,K14/1 kp=IA-303.C2:seuil titre="Le seuil"
:::

## Combien de temps pour se rembourser {#S5}

:::classer ref=K24 kp=IA-303.C2:retour titre="Une fois, ou tous les mois ?"
Chaque dépense a sa colonne.
:::

:::carte ref=K20 kp=IA-303.C2:retour titre="Au bout de combien de mois ?"
Une grosse dépense, puis de petits gains.
:::

:::manipuler ref=K22 kp=IA-303.C2:retour modele=fonction famille=affine m=3 p=-24 x=0 x_min=0 x_max=14 x_pas=1 y_min=-26 y_max=20 nom_x="mois" nom_y="caisse (k€)" nom_zero="remboursé" sans=formule masquer=racines titre="La caisse remonte"
Elle part de loin sous zéro. Avance mois par mois.
:::

:::exemple ref=K21/3 kp=IA-303.C2:retour pourquoi_apres=1 titre="Quand tout va moins bien"
Prévu : 24 000 €, puis 6 000 € par mois. Prudent : 25 % de plus au départ, moitié moins de gains.
--- etape but="Le départ" ---
$24000 \times 1.25 = 30000$ €.
--- etape but="Les mois" ---
$30000 \div 3000 = 10$ mois, au lieu de 4. Si dix mois te font peur, le projet est trop fragile.
:::

:::carte ref=K23 kp=IA-303.C2:retour titre="Quatre mois, ou quinze"
Et l'outil vieillit.
:::

:::carte ref=K25 kp=IA-303.C2:retour titre="Un seul chiffre"
On te laisse une ligne.
:::

:::piege ref=K26 kp=IA-303.C2:retour confiance=oui titre="Déjà cinquante mille"
Personne ne veut avoir payé pour rien.
--- apres ---
Quelle question pose-t-on alors ? **« Si l'on partait de zéro aujourd'hui, lancerait-on ce projet ? »** Si la réponse est non, on arrête.
:::

:::recap refs=P4,K20/2 kp=IA-303.C2:retour titre="Le retour"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-303.C2:gain titre="« Combien ? »"
Un nombre, et son chemin.
--- apres ---
Donne le chemin du calcul : **le recruteur peut le refaire de tête**, et c'est ce qui le convainc.
:::

:::predire ref=K28 kp=IA-303.C2:erreurs titre="« Et quand il se trompe ? »"
La question qui sépare les candidats.
--- apres ---
Un taux, un prix, une protection. **Ces trois mots tiennent dans une phrase**, prépare-la.
:::

:::carte ref=K29 kp=IA-303.C2:seuil titre="« Quand arrêtez-vous ? »"
Peu de gens ont une réponse.
:::

:::carte ref=K30 kp=IA-303.C2:retour titre="« Et si c'est deux fois moins ? »"
Garde ton calme : tu as déjà calculé.
:::

:::recap refs=K09/1,K21/1 kp=IA-303.C2:retour titre="Avant de partir"
:::
