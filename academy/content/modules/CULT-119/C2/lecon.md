## La voiture avance {#S1}

:::presentation
Une voiture qui défile, une usine que tout le monde quitte, un salaire doublé, un journal de haine : c'est le même homme. Ce chapitre regarde Henry Ford depuis le bureau, depuis la chaîne, et depuis le trottoir d'en face.
:::

:::objectifs
- Calculer ce qu'une chaîne change au temps de travail.
- Mesurer les départs, et chercher leur cause.
- Lire un salaire : la base, la prime, la condition.
- Exposer une réussite et un tort grave, à la même hauteur.
:::

## La chaîne, d'en haut et d'en bas {#S2}

:::definition id=def-chaine titre="La chaîne"
Le travail **vient à l'ouvrier**, qui refait un seul geste. Selon Ford, l'assemblage passe en **1913** de plus de **12 heures** à moins de **3**. L'idée vient des abattoirs de Chicago, et d'**une équipe**. Vue d'en bas, une lettre de janvier **1914** demande le droit d'aller aux toilettes.
:::

:::exemple titre="Quatre fois, ou huit ?"
Une page dit 3 heures, une autre 93 minutes. Qui croire ?

--- solution ---

Peut-être les deux. Elles ne chronomètrent pas la même étape. Demande toujours où commence la mesure.
:::

:::attention
Le temps gagné ne va à personne automatiquement. Son partage se décide.
:::

:::point id=P1 type=nombre reponse="6" unite="fois"
Une tâche passe de 90 minutes à 15 minutes. Combien de fois moins de temps prend-elle ?
:::

## Tout le monde s'en va {#S3}

:::definition id=def-departs titre="Le taux de rotation"
On compare les **embauches** d'une année à la **taille de l'équipe**. Chez Ford, en 1913 : 50 448 pour 13 623, soit environ **370 %**. Un départ parle de celui qui part. Des milliers de départs parlent de **la maison**.
:::

:::python
```python
def taux(mois, effectif):
    n = 0
    for e in mois:
        n = n + e
    return 100 * n / effectif

print(taux([10, 5, 15], 20))
```
```sortie
150.0
```
:::

:::attention
Perdre du monde coûte cher, mais en petites factures : on ne les voit pas.
:::

:::point id=P2 type=nombre reponse="150" unite="%"
Une boutique de 40 employés a fait 60 embauches dans l'année. Combien cela fait-il, en pourcentage de l'équipe ?
:::

## Cinq dollars, sous conditions {#S4}

:::definition id=def-salaire titre="Cinq dollars par jour"
Le **5 janvier 1914**, Ford annonce 5 dollars pour 8 heures, au lieu de **2,34** environ pour 9. C'est un salaire, plus une **part de bénéfices sous conditions** : des inspecteurs visitent les maisons. Raff et Summers : bien payer peut **rapporter**. Raff, plus tard : ce n'était sans doute pas la vraie raison.
:::

:::exemple titre="Une voiture pour chaque ouvrier ?"
13 600 ouvriers, plus de 68 000 voitures dès 1912. Les ouvriers étaient-ils ses clients ?

--- solution ---

Au plus, une voiture sur cinq. L'histoire du patron qui fabrique ses propres clients ne tient pas devant ces deux nombres.
:::

:::attention
Un bon salaire et un pouvoir sur ta vie peuvent arriver dans la même enveloppe.
:::

:::point id=P3 type=nombre reponse="12" unite="euros"
On te paie 72 euros pour 6 heures. Combien gagnes-tu par heure ?
:::

## Un réseau pour une haine {#S5}

:::definition id=def-journal titre="Le journal de Ford"
De **1920 à 1927**, son journal publie environ **90 articles** contre les Juifs. Ses vendeurs de voitures le distribuent, des écoles et des bibliothèques le reçoivent. Attaqué en justice, il publie en **juillet 1927** des excuses qu'il **n'a pas écrites**. Le journal ferme en décembre.
:::

:::exemple titre="Deux colonnes"
Peut-on admirer la chaîne et condamner le journal ?

--- solution ---

Oui. Ce sont deux faits, et ils ont le même auteur. On n'en choisit pas un pour effacer l'autre.
:::

:::attention
« C'était l'époque » oublie ceux qui protestaient à la même époque.
:::

:::point id=P4 type=nombre reponse="30000" unite="journaux"
200 magasins reçoivent chacun 150 journaux. Combien de journaux en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La vaisselle"
Ton petit frère de six ans veut essuyer les assiettes. Il en fait une pendant que tu en fais huit. Il y a école demain. Que fais-tu ?

--- solution ---

Tu lui donnes **celle de maman**, la bleue, ébréchée. Il l'essuie devant, derrière, devant encore. Tu as fini tout le reste depuis longtemps. Il monte sur la chaise et il la pose tout en haut de la pile, en retenant son souffle. Le lendemain, à table, il la reconnaît : « C'est la mienne. » Sur une chaîne, il aurait été renvoyé avant le dessert.
:::

## Récapitulatif {#S7}

:::resume
- La chaîne amène le travail à l'ouvrier.
- Demande ce que le chronomètre mesure.
- Mille départs parlent de la maison.
- Une prime peut être une laisse.
- Un réseau livre ce qu'on y met.
- Une réussite n'efface pas un tort.
:::

:::references
- [ford-chaine-100-ans] couvre : les 12 heures et les 3 heures.
- [chaine-klann] couvre : la visite à l'abattoir et l'équipe.
- [ford-lettre-1914] couvre : la lettre à Henry Ford.
- [raff-salaire-ford] couvre : les embauches, les absents et le doute de Raff.
- [raff-summers-1987] couvre : la production et les profits après la hausse.
- [ford-cinq-dollars-musee] couvre : le salaire d'avant, la prime et les visites.
- [ford-cinq-dollars-ebsco] couvre : la foule et les lances à incendie.
- [ford-production-1912] couvre : les voitures fabriquées en 1912.
- [ford-prix-1908-1924] couvre : les prix de la Ford T.
- [ford-antisemitisme] couvre : les articles et les excuses.
- [ford-jstor-haine] couvre : le nombre d'articles.
- [ford-sapiro] couvre : le procès et la fermeture du journal.
:::
