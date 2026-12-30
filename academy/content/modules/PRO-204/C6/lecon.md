## Une seule feuille {#S1}

:::presentation
Ce chapitre assemble les précédents : un problème écrit avec un nombre, un client protégé, une cause, un essai, une vérification. Tout tient sur une feuille. Il compare trois façons de faire connues des usines, A3, 8D et DMAIC, et donne deux questions pour choisir : y a-t-il un danger, et la cause est-elle un mystère ? Les entreprises et les montants sont des exemples fictifs.
:::

:::objectifs
- Écrire un problème : quoi, où, depuis quand, combien.
- Protéger le client avant de chercher la cause.
- Choisir une méthode selon la gravité et l'urgence.
- Vérifier avec un critère écrit avant l'essai.
:::

## Écrire le problème {#S2}

:::definition id=def-ecart titre="Problème"
Un écart, mesuré, entre ce qui se passe et ce qui devrait se passer. On écrit quoi, où, depuis quand et combien. Une solution manquante n'est pas un problème.
:::

:::methode titre="Les quatre cases de la page"
1. **Problème** : l'écart, son prix, un objectif avec un nombre et une date.
2. **Cause** : ce qui rend l'erreur possible, vérifié sur place.
3. **Essai** : un seul changement, à un seul endroit.
4. **Vérification** : le critère écrit avant, le résultat, et où ailleurs le problème peut arriver.
:::

:::point id=P1 type=nombre reponse="2.5"
D'habitude, 4 % des pièces sont mauvaises. Cette semaine, 10 %. Combien de fois plus que d'habitude ?
:::

## Protéger le client d'abord {#S3}

:::methode titre="Dans la première heure"
1. Bloquer ce qui n'est pas parti.
2. Compter ce qui est parti : jours touchés, fois pièces par jour.
3. Prévenir le client : ce qu'on sait, ce qu'on bloque, quand on rappelle.
4. Trier, avec une date de fin.
:::

:::attention
Le tri protège, il ne règle rien. S'il dure, il coûte vite plus cher que la réparation.
:::

:::point id=P2 type=nombre reponse="1200" unite="pièces"
Une usine fait 400 pièces par jour. Un défaut a commencé il y a trois jours, et tout est parti. Combien de pièces sont à trier chez le client ?
:::

## Choisir sa méthode {#S4}

:::propriete id=prop-methodes titre="Trois façons de faire"
Elles suivent le même ordre : comprendre, essayer, vérifier. Elles diffèrent par leur rythme.

- **A3** : une grande feuille, deux ou trois personnes, quelques jours. Pour la plupart des problèmes.
- **8D** : une équipe tout de suite, qui commence par protéger le client. Pour un danger, ou un client touché.
- **DMAIC** : définir, mesurer, analyser, améliorer, contrôler. Pour un problème ancien dont la cause résiste, avec des données sur plusieurs semaines.
:::

:::definition id=def-criticite titre="Noter un risque"
On note de 1 à 10 la gravité, la fréquence et la difficulté à voir le défaut avant le client, puis on multiplie. Ce produit aide à trier. Il ne remplace pas la lecture de la gravité : un risque grave se traite d'abord, même si son produit est petit.
:::

:::attention
Certains clients demandent une méthode précise, avec son formulaire. Beaucoup n'en demandent aucune. Regarde le contrat.
:::

:::point id=P3 type=nombre reponse="120"
Un risque a une gravité de 8, une fréquence de 3 et une difficulté à le voir de 5. Quel est le produit des trois notes ?
:::

## Vérifier, avec un critère fixé avant {#S5}

:::methode titre="Un essai qui prouve quelque chose"
1. Écrire le critère avant : « gagné si l'on passe sous 3 %, sur 1 000 pièces ».
2. Choisir assez de pièces pour attendre plusieurs défauts sans le changement.
3. Ne changer qu'une chose.
4. Comparer au critère, pas à son espoir.
5. Compter ce que la solution coûte chaque mois.
:::

:::exemple titre="Trente pièces bonnes de suite"
Avec 2 % de défauts, quelle est la chance d'en voir trente bonnes de suite sans rien changer ?

--- solution ---

Chaque pièce est bonne avec une probabilité de 0,98. Trente de suite : $0{,}98^{30} \approx 0{,}55$. Plus d'une fois sur deux, l'essai semble réussi alors que rien n'a changé.
:::

:::point id=P4 type=nombre reponse="30" unite="défauts"
D'habitude, 2 % des pièces ont un défaut. On teste un changement sur 1 500 pièces. Combien de défauts attendrait-on, si le changement ne servait à rien ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi un problème que vous avez résolu. »"
On suit la page, en une minute.

--- solution ---

« Dans notre club, un repas sur six n'était pas récupéré : 25 sur 150 chaque semaine, donc 75 € jetés. Ce n'était pas un manque de sérieux : l'inscription se faisait dix jours avant, et les gens oubliaient. On a essayé un rappel la veille, pendant quatre semaines, avec un critère écrit : moins de 10 repas perdus. On est descendu à 8. On a gardé le rappel, et on l'a ajouté aux autres évènements. » L'exemple est fictif : raconte le tien, avec tes vrais nombres.
:::

## Récapitulatif {#S7}

:::resume
- Un problème est un écart, avec un lieu, une date et un nombre.
- Protéger d'abord, chercher ensuite.
- Le danger et le mystère choisissent la méthode.
- La gravité se lit avant le produit des notes.
- Le critère s'écrit avant l'essai.
:::

:::references
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
- [nist-cartes-controle] couvre : reconnaître un changement qui sort de la variation habituelle. En anglais.
:::
