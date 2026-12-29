## Dix pour cent de baisse {#S1}

:::mission ref=K01 kp=PORT-501.C1:effet retour=S6 titre="Le studio à crédit"
Refais les comptes : ce que tu as, ce que tu dois.
--- apres ---
Le studio a perdu 10 %, et toi 100 %. Le **levier** multiplie les gains, les pertes, et la vitesse à laquelle on se fait sortir.
:::

:::predire ref=K02 kp=PORT-501.C1:expo titre="Des achats et des ventes"
Traite chaque côté à part.
--- apres ---
**Exposition nette** : achats moins ventes. **Exposition brute** : achats plus ventes.
:::

## Ce qui est vraiment en jeu {#S2}

:::estompe ref=K03 kp=PORT-501.C1:expo montrer=0 titre="Deux expositions, un résultat"
**L'idée** : additionner, soustraire, puis vérifier.
--- etape but="La brute" ---
Tout ce qui est en jeu.
--- etape but="La nette" ---
Ce qui suit le marché.
--- etape but="Le résultat" ---
Un titre vendu à découvert qui monte coûte de l'argent.
:::

:::classer ref=K07 kp=PORT-501.C1:expo titre="Une position de plus"
Chaque ligne ajoute une ou deux positions.
:::

:::carte ref=K04/1 kp=PORT-501.C1:expo titre="Un contrat à terme"
Combien d'actions se cachent derrière ?
:::

:::carte ref=K05/1 kp=PORT-501.C1:expo titre="Une option"
Elle ne réagit que pour une part.
:::

:::piege ref=K06 kp=PORT-501.C1:expo confiance=oui titre="Le prix de l'option"
Que se passe-t-il si l'action monte de 1 € ?
--- apres ---
Le montant payé dit-il l'exposition ? Non : on regarde les actions derrière, pondérées par le delta.
:::

:::carte ref=K09 kp=PORT-501.C1:expo lire=def-expo titre="Brute et nette, en Python"
Deux sommes, une seule différence.
:::

:::recap refs=P1,K04/2 kp=PORT-501.C1:expo titre="Une brute, un contrat"
:::

## Gagner plus, perdre plus {#S3}

:::predire ref=K10 kp=PORT-501.C1:effet titre="Emprunter pour acheter"
Deux montants à calculer.
--- apres ---
Rendement = levier × rendement de l'actif − part empruntée × coût de l'emprunt.
:::

:::manipuler ref=K13 kp=PORT-501.C1:effet modele=fonction famille=affine m=-2 p=5 x=1 x_min=1 x_max=5 x_pas=0.5 y_min=-6 y_max=4 nom_x="levier" nom_y="rendement" unite_y=% sans=formule masquer=racines titre="Emprunter trop cher"
Pars d'un levier de 1, sans emprunt.
:::

:::estompe ref=K12 kp=PORT-501.C1:effet montrer=0 titre="Un fonds deux fois plus gros"
**L'idée** : suivre le gain, puis le risque.
--- etape but="Le gain" ---
Le double, moins les intérêts.
--- etape but="Le risque" ---
Deux fois plus d'actifs par euro de fonds propres.
--- etape but="Le ratio" ---
Compare avec le ratio de l'actif seul.
:::

:::piege ref=K14 kp=PORT-501.C1:effet confiance=oui titre="Réparer une stratégie moyenne"
Multiplie les deux morceaux du ratio.
--- apres ---
Le levier crée-t-il de la qualité ? Non. Il ne fait qu'agrandir ce qui existe.
:::

:::carte ref=K15/1 kp=PORT-501.C1:effet titre="La baisse qui efface tout"
Pense au studio.
:::

:::recap refs=P2,K11/1 kp=PORT-501.C1:effet titre="Deux rendements"
:::

## Quand le prêteur appelle {#S4}

:::predire ref=K16 kp=PORT-501.C1:marge titre="Ta part"
La dette, elle, n'a pas bougé.
--- apres ---
Sous la limite, le prêteur réclame de l'argent : c'est l'**appel de marge**.
:::

:::estompe ref=K17 kp=PORT-501.C1:marge montrer=0 titre="Connaître le seuil d'avance"
**L'idée** : chercher la valeur où la dette pèse trop.
--- etape but="Au départ" ---
La part du fonds.
--- etape but="Au seuil" ---
Que représente alors la dette ?
--- etape but="La baisse" ---
Compare avec 100.
:::

:::exemple ref=K19/1 kp=PORT-501.C1:marge pourquoi_apres=1 titre="Combien verser ?"
Actifs : 90 M€. Dette : 70 M€. Part exigée : 30 %.
--- etape but="Ce que le fonds possède" ---
$90 - 70 = 20$ M€.
--- etape but="Ce qu'on lui demande" ---
30 % de 90, soit 27 M€.
--- etape but="Le versement" ---
$27 - 20 = 7$ M€, souvent pour le lendemain.
:::

:::piege ref=K20 kp=PORT-501.C1:marge confiance=oui titre="Avoir raison trop tôt"
Combien lui reste-t-il après cette baisse ?
--- apres ---
Suffit-il d'avoir raison ? Non. Il faut encore être là quand les prix remontent.
:::

:::carte ref=K21 kp=PORT-501.C1:marge titre="La vente forcée"
Du marché au fonds, puis du fonds au marché.
:::

:::recap refs=P3,K18/1 kp=PORT-501.C1:marge titre="Deux seuils"
:::

## Un levier qui bouge tout seul {#S5}

:::predire ref=K22 kp=PORT-501.C1:derive figure=bilans titre="Après une baisse"
La dette n'a pas bougé.
--- apres ---
Une perte fait **monter** le levier, sans aucune décision du gérant.
:::

:::estompe ref=K23 kp=PORT-501.C1:derive montrer=0 titre="Revenir à trois"
**L'idée** : refaire le bilan, puis viser l'ancien levier.
--- etape but="Ce qui reste" ---
La perte porte sur les actifs entiers.
--- etape but="Le nouveau levier" ---
Actifs ÷ fonds propres.
--- etape but="La vente" ---
Combien d'actifs pour un levier de 3 ?
:::

:::carte ref=K27 kp=PORT-501.C1:derive titre="Suivre le levier, jour après jour"
Qui reçoit le gain, ou la perte ?
:::

:::piege ref=K26 kp=PORT-501.C1:derive confiance=oui titre="Et si tout monte ?"
Refais le bilan après la hausse.
--- apres ---
Un levier constant calme-t-il le marché ? Non : on achète quand tout monte, on vend quand tout baisse.
:::

:::carte ref=K25/1 kp=PORT-501.C1:derive titre="Le prix d'un levier de 5"
Une petite baisse, une grosse vente.
:::

:::recap refs=P4,K24/1 kp=PORT-501.C1:derive titre="Deux nouveaux leviers"
:::

## Comme un quant {#S6}

:::carte ref=K28/1 kp=PORT-501.C1:expo titre="La nette corrigée du bêta"
Certaines actions bougent plus que d'autres.
:::

:::carte ref=K08 kp=PORT-501.C1:expo titre="Zéro net"
Achats et ventes ne bougent jamais exactement ensemble.
:::

:::carte ref=K29 kp=PORT-501.C1:expo titre="Le levier qu'on ne voit pas"
Que perd le fonds si les actions baissent de 10 % ?
:::

:::carte ref=K30/1 kp=PORT-501.C1:effet titre="Fixer une limite"
Pars de la perte que tu acceptes.
:::

:::carte ref=K31 kp=PORT-501.C1:marge titre="Deux chemins vers 20 %"
Imagine une mauvaise surprise dans chaque fonds.
:::

:::recap refs=K11/2,K11/3 kp=PORT-501.C1:effet titre="Deux derniers rendements"
:::
