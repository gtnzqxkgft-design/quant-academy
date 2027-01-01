## L'usine de l'autre bout du monde s'arrête {#S1}

:::presentation
Un fournisseur lointain vient de s'arrêter. Voici quatre jours de crise, heure par heure : savoir ce que l'on a, décider sans tout savoir, tenir sans s'épuiser, et corriger avant d'oublier. L'usine, les pièces et les prix sont fictifs. Les exemples réels portent une source.
:::

:::objectifs
- Calculer le temps que l'on a, à partir de pièces comptées.
- Décider avec une information incomplète.
- Organiser les relais et les points de chaque jour.
- Écrire trois corrections avec un nom et une date.
:::

## Lundi : savoir {#S2}

:::definition id=def-colonnes titre="On sait, on croit, on ignore"
**On sait** : quelqu'un l'a vu ou compté. **On croit** : quelqu'un l'a dit, et l'on note qui, et quand. **On ignore** : ce qu'il faut chercher aujourd'hui. Chaque soir, des lignes changent de colonne.
:::

:::exemple titre="Gagner des jours sans trouver une pièce"
Il reste 2 700 joints en bon état. L'atelier en utilise 180 par jour, dont 50 pour une machine vitale. Combien de jours tient-on ? Et en ne fabriquant plus que celle-là ?

--- solution ---

$2\,700 \div 180 = 15$ jours. Avec la seule machine vitale, $2\,700 \div 50 = 54$ jours. Choisir ce que l'on arrête est la première chose que l'on peut faire, et la seule qui ne dépende de personne d'autre.
:::

:::attention
Une date de reprise donnée le premier jour est un espoir. En 2000, après un petit incendie dans une usine de puces, la production est restée arrêtée des mois. Celui qui avait attendu s'est retrouvé sans pièces.
:::

:::point id=P1 type=nombre unite="jours" reponse="8"
Il te reste 2 400 pièces en bon état. Un camion en apporte 1 600, et il arrivera à temps. Tu en utilises 500 par jour. Combien de jours tiens-tu ?
:::

## Mardi : décider {#S3}

:::definition id=def-reversible titre="Ce qui se défait, et ce qui ne se défait pas"
Une décision est **réversible** si l'on peut revenir en arrière demain, pour presque rien. On la prend vite. Une décision **irréversible** engage pour longtemps. On la prend lentement, et l'on cherche d'abord à la rendre réversible : une option, un essai, un contrat plus court.
:::

:::exemple titre="Jusqu'à quelle probabilité attendre ?"
Un avion coûte 27 000 €. Un arrêt coûterait 90 000 €. On ne sait pas s'il y a 20 % ou 50 % de chances que l'usine s'arrête. Que fait-on ?

--- solution ---

On calcule le seuil : $27\,000 \div 90\,000 = 30\,\%$. Au-dessus, l'avion est le moins cher en moyenne. On n'a plus besoin du nombre exact. Il suffit de répondre à une question : est-ce plus, ou moins, qu'une chance sur trois ? Et si un seul arrêt peut nous faire fermer, on prend l'avion, même en dessous.
:::

:::attention
Décider vite n'a de sens que si l'on regarde ensuite ce qui se passe. Le patron d'Amazon, qui conseille de décider avec environ 70 % de l'information, ajoute qu'il faut savoir corriger vite. C'est son avis, et non une mesure.
:::

:::point id=P2 type=nombre unite="€" reponse="30000"
Si tu attends, il y a 30 % de chances que l'usine s'arrête 5 jours, à 20 000 € par jour. Combien coûte l'attente, en moyenne ?
:::

## Mercredi : tenir {#S4}

:::propriete id=prop-stock titre="Le stock du soir"
On part avec $s$ pièces. On en utilise $u$ par jour. Si $L$ pièces ont été livrées en tout pendant les $n$ premiers jours, le stock du soir est $s + L - n \times u$. L'usine tient tant que ce nombre n'est pas négatif.
:::

:::demonstration de=prop-stock
Chaque jour, le stock augmente de ce qui arrive et diminue de $u$. Après $n$ jours, on a ajouté toutes les livraisons, soit $L$, et retiré $n$ fois $u$. Il reste $s + L - n \times u$. Il faut le vérifier **chaque** soir, et non seulement le dernier : une livraison de vendredi ne sauve pas un mardi.
:::

:::python
```python
s, u = 4800, 300
l = {9: 600, 12: 1800}
jour = 0
while s >= u:
    jour += 1
    s = s - u + l.get(jour, 0)
    if jour in l:
        print('jour', jour, ':', s)
print('on tient', jour, 'jours')
```
```sortie
jour 9 : 2700
jour 12 : 3600
on tient 24 jours
```
:::

:::exemple titre="Deux points par jour"
Dix personnes se retrouvent deux fois par jour, debout, pendant dix minutes. Cinq jours. Qu'est-ce que cela coûte, et que se dit-on ?

--- solution ---

$10 \times 2 \times 10 \times 5 = 1\,000$ minutes, soit un peu moins de 17 heures de travail. On se dit trois choses : ce qui a changé, ce qui bloque, et qui fait quoi avant la prochaine fois. Le reste se règle à deux, dans le couloir.
:::

:::attention
La fatigue arrive le troisième jour, avec les erreurs de commande. Écris les relais le lundi, quand tout le monde est encore gentil.
:::

:::point id=P3 type=nombre unite="h" reponse="20"
Dix personnes se réunissent 2 fois par jour, 12 minutes à chaque fois, 5 jours de suite. Combien d'heures de travail cela prend-il en tout ?
:::

## Jeudi : corriger {#S5}

:::definition id=def-correction titre="Une correction"
Une action que l'on peut voir, **faite par une personne nommée**, **avant une date**. « Mieux communiquer » n'en est pas une. « Inès ajoute un second numéro avant le 15 février » en est une.
:::

:::methode titre="Le bilan en une heure"
1. Écrire ce qui était prévu.
2. Écrire ce qui s'est passé, heure par heure, sans commentaire.
3. Chercher pourquoi les deux diffèrent. Demander « qu'est-ce qui a rendu cela facile ? », et non « qui ? ».
4. Choisir trois corrections, celles qui font gagner le plus de jours.
5. Un nom et une date sur chacune.
6. Un mois plus tard, vérifier.
:::

:::exemple titre="Trois corrections datées"
Dans la crise des clapets, trois choses ont fait perdre du temps : un courriel lu trop tard, une signature absente, un stock faux. Écris trois corrections.

--- solution ---

« Inès : un second numéro d'urgence dans le contrat, avant le 15 février. » « Hélène : une personne qui signe en son absence, avant vendredi. » « Youssef : un comptage des vingt pièces uniques, le premier lundi de chaque mois. » On peut vérifier chacune d'un coup d'œil. Aucune ne dit de faire attention.
:::

:::attention
Un bilan qui cherche un coupable n'apprend rien la fois suivante : on lui cachera les choses. Les ingénieurs de Google écrivent leurs bilans sans reproche, et suivent les corrections jusqu'au bout.
:::

:::point id=P4 type=nombre unite="semaines" reponse="12"
Tu gardes 3 corrections. Chacune demande 8 jours de travail. L'équipe peut y passer 2 jours par semaine. En combien de semaines sont-elles finies ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le carnet à spirale"
Ma grand-mère avait un carnet, dans le tiroir des torchons. Chaque fois que quelque chose tournait mal, elle y écrivait trois lignes. « 1971. Jean perdu au marché, deux heures. Désormais : un foulard rouge, noué à son sac. Moi. Avant samedi. » Jean, c'est mon père. Qu'est-ce que le carnet lui a appris ?

--- solution ---

On l'a trouvé après l'enterrement. Mon père l'a lu debout, dans la cuisine. Il a soixante et un ans. Il ne se souvenait pas de s'être perdu. Il se souvenait du foulard. Il croyait que c'était pour faire joli. À la dernière page, l'écriture tremblait. « Cette année. Je vais leur manquer. Désormais : se voir le premier dimanche du mois. Jean. Avant l'été. » Il a sorti un stylo. Il a écrit dessous : « D'accord, maman. » C'est dimanche. J'apporte le dessert.
:::

## Récapitulatif {#S7}

:::resume
Compte les pièces, et calcule combien de jours tu tiens. Sépare ce que l'on sait de ce que l'on croit. Prends vite les décisions qui se défont, lentement les autres, et fais trancher une personne. Organise les relais le premier jour. Puis écris trois corrections, chacune avec un nom et une date.
:::

:::references
- [nokia-wsj-2001] couvre : une entreprise qui remarque l'anomalie avant d'être prévenue, et réagit.
- [ericsson-histoire] couvre : la même histoire, racontée par celui qui a attendu.
- [bezos-lettre-2016] couvre : décider avec environ 70 % de l'information, et corriger vite.
- [sre-bilan] couvre : le bilan sans reproche, et des corrections suivies.
- [wharton-retour-experience] couvre : comparer ce qui était prévu et ce qui s'est passé.
:::
