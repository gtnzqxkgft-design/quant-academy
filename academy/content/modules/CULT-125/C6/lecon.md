## Un feu au cinquième étage {#S1}

:::presentation
Le 26 septembre 2025, un feu prend dans un bâtiment de Daejeon, en Corée du Sud. Des agents de l'État y perdent 858 téraoctets de dossiers, rangés « dans le nuage ». Où est le nuage ? Combien de copies faut-il, combien cela consomme-t-il, et à qui est-ce ? Ce chapitre ferme le module : après la puce, le réseau, l'écran et le cadenas, voici l'endroit où tout cela se range.
:::

:::objectifs
- Dire ce qu'est vraiment « le nuage ».
- Distinguer une sauvegarde d'un simple miroir.
- Lire un chiffre de consommation sans le faire mentir.
- Poser les bonnes questions avant de confier un dossier.
:::

## Un bâtiment avec une adresse {#S2}

:::definition id=def-nuage titre="Le nuage"
Des **ordinateurs loués**, dans des **bâtiments** appelés centres de données, que l'on utilise **à distance**. Le mot décrit ce que l'on ne voit pas. Il ne dit pas qu'il n'y a rien.
:::

:::exemple titre="Trop gros pour être copié ?"
À Daejeon, 96 systèmes ont été touchés. 95 avaient une copie ailleurs. Le dernier, le plus utilisé pour ranger les dossiers, non : on l'avait jugé trop gros. L'était-il ?

--- solution ---

858 téraoctets, c'est 858 000 gigaoctets. Partagés entre 125 000 agents, cela fait environ 6,9 gigaoctets chacun. D'autres articles parlent de 750 000 agents : 1,1 gigaoctet. Par personne, la taille d'un film. Copier coûte de l'argent, mais ce n'était pas impossible.
:::

:::attention
L'Afrique compte environ un cinquième des habitants de la planète, et 0,6 % de la capacité des centres de données. Beaucoup de gens rangent donc leurs dossiers sur un autre continent.
:::

:::point id=P1 type=nombre unite="Go" reponse="40"
Un service range 6 téraoctets pour 150 personnes. Combien de gigaoctets chacune ?
:::

## Une copie, ailleurs {#S3}

:::definition id=def-sauvegarde titre="Sauvegarde"
Une **copie séparée** de l'original, **assez récente**, et que l'on **sait relire**. Un dossier qui se met à jour tout seul sur deux appareils est un **miroir** : il recopie aussi les erreurs.
:::

:::propriete id=prop-deux-copies titre="Deux copies sans rien en commun"
Si chaque copie a une probabilité $p$ d'être perdue, et si les deux pertes sont **indépendantes**, la probabilité de tout perdre est $p^2$.
:::

:::demonstration de=prop-deux-copies
La première copie est perdue dans une part $p$ des cas. Comme la seconde n'a aucun lien avec elle, elle est perdue dans une part $p$ **de ces cas-là**. La part des cas où les deux sont perdues est donc $p \times p = p^2$. Avec 5 %, on obtient 0,25 %. Si un même feu peut prendre les deux, la deuxième phrase est fausse, et le calcul aussi.
:::

:::methode titre="La règle 3-2-1"
1. **Trois** copies, en comptant l'original.
2. Sur **deux** supports différents.
3. Dont **une** hors ligne, et si possible loin.
4. De temps en temps, relis un dossier pour de vrai.
:::

:::python
```python
def reste(c):
    return sum(c) - max(c)

print(reste([3]))
print(reste([2, 1]))
print(reste([1, 1, 1]))
```
```sortie
0
1
2
```
:::

:::exemple titre="Strasbourg, mars 2021"
Dans la nuit du 9 au 10 mars 2021, un bâtiment de l'hébergeur français OVHcloud brûle. Un client avait payé une sauvegarde. Que s'est-il passé ?

--- solution ---

Sa copie se trouvait dans le même bâtiment que son serveur. Les deux ont disparu ensemble. Le tribunal de commerce de Lille a condamné l'hébergeur, parce que le contrat promettait un lieu séparé. Un appel était possible. La leçon pour nous est plus courte : « sauvegardé » ne suffit pas, il faut demander où.
:::

:::attention
On perd toujours ce qui a changé depuis la dernière copie. Demande donc aussi de quand elle date.
:::

:::point id=P2 type=nombre unite="heures" reponse="13"
Les dossiers sont copiés à 3 heures du matin. La machine tombe en panne à 16 heures, le même jour. Quel âge a la dernière copie ?
:::

## Ce que cela consomme {#S4}

:::definition id=def-efficacite titre="Efficacité"
La quantité d'électricité demandée par **un** calcul. Quand elle baisse vite, on peut calculer bien plus **sans consommer beaucoup plus**.
:::

:::exemple titre="1,5 % et 22 %"
Les centres de données ont pris environ 1,5 % de l'électricité du monde en 2024, et 22 % de celle de l'Irlande. Lequel de ces nombres faut-il retenir ?

--- solution ---

Les deux. Le premier dit que le poids total reste petit : environ 415 térawattheures. Le second dit qu'il tombe sur quelques endroits. En Irlande, c'était 5 % en 2015. En 2024, c'est plus que tous les logements des villes, à 18 %.
:::

:::exemple titre="Faut-il s'inquiéter ?"
L'Agence internationale de l'énergie attend environ 945 térawattheures en 2030, soit 2,3 fois plus. Que répondent ceux qui se méfient de ces courbes ?

--- solution ---

Qu'entre 2010 et 2018, les calculs ont augmenté d'environ 550 % et que l'électricité a très peu bougé, parce que les machines sont devenues plus économes. Les prévisions les plus sombres de l'époque étaient fausses. Mais cette étude date d'avant la vague de l'intelligence artificielle. Personne ne sait encore laquelle des deux histoires se répétera.
:::

:::attention
Prolonger une courbe, c'est supposer que rien ne change. Écris cette phrase à côté de la courbe.
:::

:::point id=P3 type=nombre unite="%" reponse="15"
Un pays consomme 200 térawattheures. Ses centres de données en prennent 30. Quelle part ?
:::

## À qui, et comment repartir {#S5}

:::definition id=def-chiffrer-avant titre="Chiffrer avant d'envoyer"
Fermer ses dossiers avec **sa propre clé**, puis les confier. L'hébergeur garde la boîte et **ne peut pas la lire**. Si la clé est perdue, **personne** ne peut l'ouvrir.
:::

:::exemple titre="Sous quelle loi ?"
En juin 2025, devant le Sénat, un directeur de Microsoft France est interrogé sous serment. Peut-il garantir que des dossiers rangés en France ne seraient jamais transmis à la justice américaine sans accord de la France ?

--- solution ---

Il répond qu'il ne peut pas le garantir, et que l'entreprise conteste les demandes infondées. Le pays du bâtiment et le pays du propriétaire sont deux questions différentes. Les juristes discutent encore de la façon dont ces lois se croisent. Pour un cas réel, on demande à l'un d'eux.
:::

:::methode titre="Avant de confier un dossier"
1. Que se passe-t-il si quelqu'un le lit ? S'il disparaît ?
2. Dans quel pays est-il, et chez quelle entreprise ?
3. Combien de copies, à combien d'adresses ?
4. Comment est-ce que je repars, et en combien de temps ?
5. J'essaie : je reprends un dossier, et je l'ouvre.
:::

:::attention
Un débit se compte en bits, un dossier en octets. Un gigaoctet fait 8 000 mégabits.
:::

:::point id=P4 type=nombre unite="min" reponse="50"
Tu récupères 75 gigaoctets à 200 mégabits par seconde. Combien de minutes ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Dans le fond des photos"
La maison des voisins a brûlé une nuit de février. Ils sont sortis en pyjama, tous les cinq, et le chien. Il ne restait rien. « Ce n'est rien, les choses », répétait la mère, avec la veste de mon père sur les épaules. Puis le plus petit a demandé : « Et moi, quand j'étais bébé ? » Elle n'a pas répondu. Qu'est-ce que la rue a fait ?

--- solution ---

Chacun est rentré chez soi, et a ouvert ses albums. Ils n'étaient sur aucune photo. Ils étaient au fond de toutes. Derrière mon gâteau d'anniversaire, il y avait leur mère, enceinte, avec un plat. Derrière le sapin des Morel, le petit dans un couffin. Au bout de la brocante, tous les cinq, minuscules, en train de rire. On a découpé, agrandi, recopié. Cela faisait quarante et une photos, dans une boîte à chaussures. La mère les a regardées une par une, sous la lampe de notre cuisine. « On était là », a-t-elle dit. « On était tout le temps là. »
:::

## Récapitulatif {#S7}

:::resume
Le nuage, ce sont les ordinateurs d'un autre, dans un bâtiment. Une vraie sauvegarde vit ailleurs, date de peu et se relit. Un miroir recopie aussi les erreurs. Les centres de données pèsent peu dans le monde, et lourd à certains endroits. Avant de confier un dossier, demande où il sera, chez qui, et comment tu repars.
:::

:::references
- [coree-nuage-2025] couvre : l'incendie de Daejeon.
- [ovh-strasbourg-2021] couvre : l'incendie de Strasbourg et le jugement.
- [cnil-sauvegarder] couvre : la règle des trois copies.
- [afrique-centres-2026] couvre : la part de l'Afrique.
- [aie-energie-ia] couvre : la consommation mondiale et la prévision.
- [cso-irlande-2024] couvre : la part de l'Irlande.
- [masanet-2020] couvre : les années 2010 à 2018.
- [senat-nuage-2025] couvre : l'audition au Sénat.
:::
