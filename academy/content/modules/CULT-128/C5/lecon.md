## Une rue, trois toits, une seule pluie {#S1}

:::presentation
L'école, le collège et le lycée sont dans la même rue, et ils n'ont pas le même patron. Ce chapitre apprend à frapper à la bonne porte, à lire les deux boîtes d'un budget de commune, et à comparer des villes de tailles différentes. Il finit par une vraie dispute : y a-t-il trop d'étages ?
:::

:::objectifs
- Dire qui s'occupe de l'école, du collège et du lycée.
- Distinguer fonctionnement et investissement.
- Comparer des dépenses par habitant.
- Exposer les deux côtés du débat sur les étages.
:::

## À quelle porte ? {#S2}

:::definition id=def-competence titre="Une compétence"
Un **sujet dont la loi donne la charge** à l'État, à une région, à un département ou à une commune. Avoir la compétence, c'est devoir s'en occuper.
:::

:::methode titre="Trois murs et une leçon"
1. Les **murs** de l'école, la cantine et le chauffage : la **commune**.
2. Le **collège**, pour les bâtiments : le **département**.
3. Le **lycée**, pour les bâtiments : la **région**.
4. Les **enseignants** et les **programmes**, partout : l'**État**.
:::

:::exemple titre="« La mairie paie la maîtresse »"
On l'entend souvent, parce que l'école est au village. Est-ce exact ?

--- solution ---

Non. La commune paie le bâtiment, la cantine et ce qui fait tourner l'école. L'État forme et paie les enseignants, et il choisit les programmes. Si le radiateur est froid, on appelle la mairie. Si la maîtresse n'est pas remplacée, c'est l'État.
:::

:::attention
Ces règles parlent des établissements publics. Pour un bus ou une route, la réponse change selon l'endroit : demande à ta mairie, elle connaît la bonne porte.
:::

:::point id=P1 type=nombre unite="euros" reponse="132000"
Une école fictive coûte 600 000 euros par an. L'État en paie 78 %, et la commune paie le reste. Combien d'euros pour la commune ?
:::

## Deux boîtes, et pas une {#S3}

:::definition id=def-boites titre="Les deux sections d'un budget"
Le **fonctionnement** paie ce qui revient chaque année : salaires, chauffage, cantine. L'**investissement** paie ce qui dure : toits, routes, bâtiments. Chaque section doit être **à l'équilibre**.
:::

:::propriete id=prop-epargne titre="Le temps d'économiser"
Une commune qui reçoit $a$ et dépense $b$ par an, avec $a > b$, réunit une somme $c$ en $c \div (a - b)$ années.
:::

:::demonstration de=prop-epargne
Chaque année, il reste $a - b$. Après $n$ années, la commune a mis de côté $n \times (a - b)$. La somme est réunie quand $n \times (a - b) = c$, donc quand $n = c \div (a - b)$. Si $a$ et $b$ se rapprochent, la différence devient petite, et l'attente très longue.
:::

:::exemple titre="Une commune qui s'endette deux fois"
Une commune fictive a emprunté pour un pont. Elle voudrait rembourser cet emprunt avec un nouvel emprunt. Que se passe-t-il ?

--- solution ---

Elle n'en a pas le droit : ce que l'on rembourse doit venir de ses propres ressources. Si son budget n'est pas à l'équilibre, le préfet saisit la chambre régionale des comptes, qui propose comment le redresser. Emprunter reste permis pour construire.
:::

:::python
```python
recu = 350000
depense = 320000
toit = 240000
garde = recu - depense
print(toit / garde, "ans")
```
```sortie
8.0 ans
```
:::

:::attention
« La commune a de l'argent » ne suffit pas. Demande dans quelle boîte il est.
:::

:::point id=P2 type=nombre unite="ans" reponse="5"
Une commune fictive reçoit 940 000 euros par an et en dépense 860 000 pour fonctionner. Elle garde la différence pour un toit à 400 000 euros. Combien d'années ?
:::

## Combien par habitant ? {#S4}

:::definition id=def-habitant titre="La dépense par habitant"
La dépense totale **divisée par le nombre d'habitants**. C'est une moyenne : elle sert à **comparer** des communes de tailles différentes, pas à dire ce que chacun a payé.
:::

:::exemple titre="Ce que dépensent les communes"
En 2024, dans les communes d'au moins 3 500 habitants, hors Paris, le fonctionnement comptait 440 euros par habitant pour les services généraux, soit 34,9 %, et 218 euros pour l'enseignement. Quelle part pour l'école ?

--- solution ---

Le total fait $440 \div 0{,}349$, environ 1 260 euros par habitant. L'école représente donc $218 \div 1260$, environ 17 %. Une ville fictive de 5 000 habitants dans cette moyenne dépenserait $5000 \times 218 = 1090000$ euros par an pour ses écoles. Les petites communes ne sont pas dans ce compte.
:::

:::attention
Une petite part ne prouve pas un petit intérêt. Ici, le salaire des enseignants est ailleurs, dans le budget de l'État.
:::

:::point id=P3 type=nombre unite="%" reponse="15"
Une ville fictive dépense 1 200 euros par habitant, dont 180 pour l'école. Quelle part, en pour cent ?
:::

## Trop d'étages ? {#S5}

:::definition id=def-chef titre="Le chef de file"
Celui qui **mène les autres sur un sujet précis**. Il organise, il relance, il rend compte. Il ne commande pas sur tous les autres sujets.
:::

:::exemple titre="Sept milliards et demi"
La France compte 34 875 communes au 1er janvier 2026, réunies en 1 252 intercommunalités, avec des départements, des régions et l'État. Y a-t-il trop d'étages ?

--- solution ---

Ceux qui le pensent citent un rapport de mai 2024 : les charges mêlées coûteraient 7,5 milliards d'euros par an, dont 85 % pour se coordonner, soit environ 6,4 milliards. Ceux qui répondent rappellent que ce même rapport propose surtout de dire qui mène sur chaque sujet, et non de supprimer un étage. Ils ajoutent qu'une décision prise près des gens a une valeur que ce calcul ne mesure pas. Une estimation reste une estimation : demande comment elle a été faite.
:::

:::attention
« Simplifier » peut vouloir dire deux choses : retirer un étage, ou donner un nom à chaque sujet. Demande laquelle.
:::

:::point id=P4 type=nombre unite="heures" reponse="120"
Pour un projet fictif, 8 personnes se réunissent 5 fois, pendant 3 heures. Combien d'heures de travail cela fait-il, en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le chien de la rue des Lilas"
Dans la rue de mon enfance, il y avait un chien roux. Au numéro 4, on l'appelait Rex, et on lui donnait du pain. Au 6, c'était Biscuit. Au 11, madame Haddad lui disait « Monsieur ». Chacun croyait que c'était le chien des autres. Un hiver, il s'est mis à boiter. Mon père l'a porté chez la vétérinaire, et les deux voisins sont arrivés derrière. Elle a demandé : « À qui est ce chien ? » Qu'ont-ils répondu ?

--- solution ---

Ils ont levé la main tous les trois. Puis ils se sont regardés. Ils ont partagé la facture, et ils ont fait un tableau : qui pour la patte, qui pour les promenades, qui pour la nuit. Madame Haddad a pris la nuit. Il a vécu encore quatre ans, avec trois repas par jour, et il était devenu très rond. Il est enterré au bout de la rue. Sur la pierre, il y a les trois noms, parce que personne n'a voulu céder. Et dessous, une seule ligne, écrite d'accord : « Il était à nous. »
:::

## Récapitulatif {#S7}

:::resume
L'école est à la commune, le collège au département, le lycée à la région, et les enseignants à l'État. Un budget de commune a deux boîtes : ce qui revient chaque année, et ce qui dure. Pour comparer, divise par le nombre d'habitants. Avant de retirer un étage, demande qui mène.
:::

:::references
- [education-competences] couvre : qui s'occupe des écoles, des collèges, des lycées et des enseignants.
- [dgcl-communes-2026] couvre : le nombre de communes et de groupements au 1er janvier 2026.
- [budget-m57-2026] couvre : les deux sections, l'équilibre et le remboursement des emprunts.
- [dgcl-fonctions-2024] couvre : les dépenses par habitant en 2024.
- [ravignon-2024] couvre : le coût estimé des compétences mêlées et les propositions.
:::
