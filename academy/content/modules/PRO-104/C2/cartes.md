## « Seulement si… » {#S1}

:::mission ref=K01 kp=PRO-104.C2:balance retour=S5 titre="Un seul des deux clients sera livré à crédit"
Deux clients, deux dettes, une seule livraison à crédit possible. Le plus gros chiffre n'est pas forcément le plus grand danger.
--- apres ---
C09 doit le plus, et il n'a aucune facture en retard. C17 doit moins, mais 41 020,50 € attendent depuis plus de 60 jours, et sa plus vieille facture depuis 104 jours. On livre **C09**. Celui qui doit le plus n'est pas celui qui paie mal.
:::

:::predire ref=K02 kp=PRO-104.C2:condition titre="Devine ce que fait cette formule"
Personne ne te l'a expliquée. Lis-la comme une phrase : que garde-t-elle, qu'additionne-t-elle ?
--- apres ---
Une condition est un filtre : la formule garde certaines lignes, puis additionne. Tu viens d'écrire « seulement si le client est C17 » en langage de tableur.
:::

:::carte ref=K03 kp=PRO-104.C2:condition lire=def-condition titre="Trois questions, dans l'ordre"
Une addition sous condition répond à trois questions : **quoi additionner, où regarder, quoi chercher**.

`SOMME.SI.ENS` s'appelle `SUMIFS` en anglais, avec des virgules à la place des points-virgules. `NB.SI.ENS` (`COUNTIFS`) compte les lignes, sans rien additionner.
:::

:::carte ref=K04 kp=PRO-104.C2:condition titre="À toi : deux conditions"
On peut ajouter des conditions, deux par deux : où regarder, quoi chercher. Traduis cette formule en français.
:::

:::piege ref=K06 kp=PRO-104.C2:condition confiance=oui titre="99 lignes d'un côté, 98 de l'autre"
--- apres ---
Regarde toujours les numéros de fin de plage : ils doivent être les mêmes partout.
:::

:::estompe ref=K05 kp=PRO-104.C2:taux montrer=1 parties=b titre="Quelle équipe travaille le mieux ?"
Neuf refus la nuit, neuf refus le jour. Égalité ? Un taux, c'est toujours **deux comptages** : combien de cas, sur combien.
--- etape but="L'équipe de nuit" ---
9 refus sur 90 roues contrôlées : $\dfrac{9}{90} = 10$ %.
--- etape but="Ce qui reste pour le jour" ---
On retire la nuit des refus, puis des roues contrôlées.
--- etape but="Diviser" ---
Les refus du jour, sur les roues du jour.
:::

:::piege ref=K07 kp=PRO-104.C2:condition confiance=oui titre="Un total de zéro"
--- apres ---
Dans une phrase, « les clients C04 et C17 » veut dire l'un **ou** l'autre. Dans une formule, deux conditions veulent dire l'une **et** l'autre.
:::

:::recap refs=K36,P1 kp=PRO-104.C2:condition titre="Sans regarder"
:::

## Une formule que l'on copie {#S2}

:::predire ref=K08 kp=PRO-104.C2:copie confiance=oui titre="Copier une ligne plus bas"
Une seule formule écrite, cinq cents lignes calculées : c'est la force du tableur. Et son piège.
--- apres ---
Une formule ne retient pas des cases, elle retient des **positions** : « la case à ma gauche », « la case en haut ». Quand elle descend, tout descend.
:::

:::carte ref=K09 kp=PRO-104.C2:copie lire=def-dollar titre="Le dollar fige"
Un dollar fige ce qui se trouve **juste après lui**. `$B7` garde la colonne B, mais la ligne peut changer. `B$7` garde la ligne 7, mais la colonne peut changer.

À toi de tout figer.
:::

:::exemple ref=K10 kp=PRO-104.C2:copie figure=dollar pourquoi_apres=2 titre="Le montant suit, le taux reste"
Une commission sur chaque vente : une seule formule, copiée vers le bas.
--- etape but="Demander ce qui change" ---
La vente change à chaque ligne : pas de dollar.
--- etape but="Demander ce qui ne change pas" ---
Le taux est écrit une fois, en F1 : deux dollars.
--- etape but="Vérifier la dernière ligne" ---
Clique sur la **dernière** case copiée, jamais sur la première : c'est là que l'erreur se voit.
:::

:::pont ref=K13 kp=PRO-104.C2:copie domaine=maths titre="Toutes les cases glissent ensemble"
Copier une formule, c'est faire glisser toutes ses références du même pas, comme un calque posé sur la feuille.
--- apres ---
Un dollar bloque une direction : la colonne, ou la ligne. Deux dollars bloquent tout.
:::

:::piege ref=K14 kp=PRO-104.C2:copie confiance=oui titre="La première ligne est juste"
--- apres ---
Une première ligne juste ne prouve rien. L'erreur naît à la copie.
:::

:::estompe ref=K11 kp=PRO-104.C2:copie montrer=1 parties=b,c titre="Trois lignes plus bas, une colonne à droite"
La formule de D2 arrive en E5 : la lettre avance d'un rang, le numéro de trois.
--- etape but="Tout est figé" ---
`$F$1` : un dollar devant la lettre, un devant le numéro. Rien ne bouge.
--- etape but="Rien n'est figé" ---
`B2` : la lettre et le numéro bougent.
--- etape but="Une moitié est figée" ---
`C$2` : le dollar est devant le numéro.
:::

:::pont ref=K12 kp=PRO-104.C2:recoupement domaine=ia titre="Une formule écrite par une machine"
Elle s'affiche en une seconde, et son total a l'air vrai. Regarde où s'arrête la plage.
--- apres ---
Une formule écrite par une intelligence artificielle se contrôle comme celle d'un stagiaire : la plage va-t-elle jusqu'à la dernière ligne ? Le total est-il celui de la colonne entière ?
:::

:::recap refs=K37,P2 kp=PRO-104.C2:copie titre="Sans regarder"
:::

## Des seuils et des dates {#S3}

:::predire ref=K15 kp=PRO-104.C2:seuils confiance=oui titre="Le 31 décembre au soir"
Tout le chapitre tient à ce genre de détail : un jour de trop, et une facture change de tranche.
--- apres ---
Un jour limite est encore permis. Le retard commence le lendemain.
:::

:::carte ref=K16 kp=PRO-104.C2:seuils lire=def-seuil titre="Coller un signe à une case"
Une condition peut être un seuil : `">=100"`, entre guillemets. Si le seuil est écrit dans une case, on colle le signe et la case avec `&` : `">="&$H$2`.

Changer le seuil ne demande alors plus qu'une case.
:::

:::exemple ref=K17 kp=PRO-104.C2:seuils pourquoi_apres=2 titre="Compter des jours de retard"
Une colonne « jours de retard », à côté des échéances.
--- etape but="Soustraire deux dates" ---
Aujourd'hui moins l'échéance. La date du jour est figée en F1.
--- etape but="Écarter les échéances à venir" ---
Elles donnent un nombre négatif. `=MAX(0; …)` (`MAX`) le remplace par zéro.
--- etape but="Compter vraiment" ---
Passe par la fin de chaque mois : ce qui reste d'octobre, puis novembre, puis décembre.
:::

:::pont ref=K19 kp=PRO-104.C2:balance domaine=pro titre="75 jours, est-ce permis ?"
Avant de dire qu'un client paie tard, il faut savoir quel délai il a le droit de demander.
--- apres ---
C'est un maximum, pas une habitude. Ce que tu compares, c'est la date écrite sur la facture : l'**échéance**.
:::

:::carte ref=K18 kp=PRO-104.C2:seuils titre="À toi : depuis quand est-il en faute ?"
Le client a reçu un délai. Le compteur ne tourne qu'après.
:::

:::classer ref=K35 kp=PRO-104.C2:seuils titre="Quatre factures sur le fil"
Les bornes font toutes les erreurs. Teste-les une par une.
--- apres ---
Avant d'utiliser des tranches, essaie toujours les valeurs qui tombent pile sur une borne.
:::

:::carte ref=K21 kp=PRO-104.C2:seuils titre="À toi : au moins, moins de"
Deux seuils sur la même colonne : la formule garde ce qui est entre les deux. Attention au signe égal.
:::

:::piege ref=K20 kp=PRO-104.C2:recoupement figure=tranches confiance=oui titre="Les tranches d'un collègue"
La figure montre des tranches bien fermées. Celles de ton collègue le sont-elles ?
--- apres ---
Un double gonfle le total. Un trou le réduit. Dans les deux cas, le même contrôle le voit : la somme des tranches doit redonner le total.
:::

:::recap refs=K38,P3 kp=PRO-104.C2:seuils titre="Sans regarder"
:::

## La balance âgée {#S4}

:::predire ref=K23 kp=PRO-104.C2:balance confiance=oui titre="Un seul appel avant midi"
Ce tableau s'appelle une **balance âgée** : chaque dette est rangée selon son âge.
--- apres ---
Une vieille dette passe avant une grosse dette. C'est un réflexe d'analyste de crédit.
:::

:::carte ref=K24 kp=PRO-104.C2:balance lire=def-balance titre="Ce qu'il reste à payer"
Avant l'âge, le montant. Un client paie souvent en plusieurs fois : la facture ne dit pas ce qu'il doit encore.

Choisis la bonne colonne avant d'écrire la formule.
:::

:::exemple ref=K22 kp=PRO-104.C2:balance pourquoi_apres=2 titre="Une facture entamée, un avoir"
Trois lignes, trois cas que tu verras dans tous les fichiers.
--- etape but="La facture entamée" ---
On retire ce qui est déjà payé.
--- etape but="La facture intacte" ---
On la garde entière.
--- etape but="L'avoir" ---
Le client a rendu de la marchandise : cette somme joue pour lui. Dans un fichier, son montant est négatif.
:::

:::fichier nom=factures-clients.csv ref=K25 kp=PRO-104.C2:balance titre="129 factures, une décision" corrige=balance-agee-corrige.xlsx
À faire sur ordinateur, en 30 à 45 minutes. Exemple fictif : les factures de Cadrelune au 31 décembre 2025.

1. Écris cette date dans une case à part.
2. Ajoute deux colonnes : reste dû, jours de retard.
3. Additionne le reste dû de C17, à plus de 60 jours.
4. Recommence pour tous les clients.
--- apres ---
Le corrigé donne les cinq tranches pour chaque client. Leur total, 1 130 000 €, est aussi la ligne « clients » du bilan de Cadrelune : c'est le recoupement qu'un banquier fera.
:::

:::travail duree=20 titre="Écris à C17"
Écris le message que tu enverrais au client C17, en 90 mots au plus. Tu veux être payé et garder le client.
--- grille ---
- Le montant exact et le nombre de factures sont écrits.
- La date de la plus ancienne facture est écrite.
- Le message demande une chose, avec une date.
- Aucune phrase ne menace.
- Le client sait comment signaler une erreur.
- Le message compte 90 mots au plus.
--- apres ---
Garde ce message : il montre en une minute comment tu parles à un client qui paie mal, sans le perdre.
:::

:::carte ref=K26 kp=PRO-104.C2:recoupement titre="À toi : l'argent perdu entre deux tranches"
Les tranches ne redonnent pas le total. Un écart se remonte jusqu'à une ligne.
:::

:::predire ref=K28 kp=PRO-104.C2:taux confiance=oui titre="Les colis encore en route"
Une fin de semaine dans un entrepôt : tout n'est pas encore arrivé.
--- apres ---
On ne compte que ce que l'on peut juger. Le reste, on le dit à part : « et douze colis encore en route ».
:::

:::fichier nom=livraisons.csv ref=K27 kp=PRO-104.C2:taux titre="Quel transporteur garder ?"
À faire sur ordinateur, en 15 à 25 minutes. Exemple fictif : un mois de livraisons de Cadrelune, quatre transporteurs.

Compare les transporteurs entre eux avant de répondre sur T3. Attention aux dates d'arrivée vides.
--- apres ---
T1 a le plus grand nombre de retards et n'est pas le pire. Un nombre de cas ne se lit jamais sans son total.
:::

:::carte ref=K30 kp=PRO-104.C2:taux titre="À toi : la part en retard"
Une seule division, celle que l'on cite en réunion.
:::

:::pont ref=K29 kp=PRO-104.C2:recoupement domaine=ia titre="Le total est bon. Et alors ?"
Une balance âgée faite en dix secondes. Le total tombe juste. Que te reste-t-il à vérifier ?
--- apres ---
Un contrôle répond à une question précise. Demande-toi toujours laquelle il laisse de côté.
:::

:::recap refs=K39,P4 kp=PRO-104.C2:balance titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=PRO-104.C2:copie titre="À toi : le total qui fond"
La première formule est juste. On te montre la deuxième.
:::

:::carte ref=K32 kp=PRO-104.C2:taux titre="À toi : réunir deux taux"
Se fait de tête, en passant par des nombres entiers.
:::

:::carte ref=K33 kp=PRO-104.C2:recoupement titre="À toi : plus de factures que prévu"
Un tableau de ton équipe ne tombe pas juste. On attend la cause, pas seulement l'écart.
:::

:::carte ref=K34 kp=PRO-104.C2:taux confiance=oui titre="À toi : ce que cache une moyenne"
Un seul nombre résume tout un client. Peut-être trop bien.
:::
