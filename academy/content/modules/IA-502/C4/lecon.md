## La bande-annonce {#S1}

:::presentation
Ton moteur marche, ton rapport est écrit. Il reste à les faire voir en trois minutes, à quelqu'un qui en a vu d'autres. Tu apprends à compter tes mots, à parler à deux publics sans mentir à aucun, à préparer un direct, et à répondre à « qu'avez-vous fait vous-même ? ».
:::

:::objectifs
- Faire tenir la démonstration en trois minutes.
- Choisir les preuves selon le public, sans changer les faits.
- Prévoir ce qui peut casser en direct.
- Dire exactement ta part, et ce qu'un modèle a écrit.
:::

## Trois minutes {#S2}

:::methode titre="Le déroulé"
1. **20 secondes** : une personne, et ce qui lui fait perdre du temps.
2. **60 secondes** : sa question en direct, la réponse, la page citée.
3. **30 secondes** : une question sans réponse, et le refus.
4. **40 secondes** : le score, sa marge, et la solution simple en face.
5. **30 secondes** : un défaut connu, et ce que tu ferais ensuite.
:::

Voici un répétiteur. Il compte tes mots, tes secondes, et signale les mots de métier. Remplace le texte par le tien.

:::python
```python
VITESSE = 130                              # mots par minute, à mesurer sur toi
METIER = {'rag', 'embedding', 'rappel', 'token', 'architecture', 'pipeline', 'vecteurs'}

TEXTE = [                                  # partie, secondes prévues, secondes de silence, texte
    ('La personne', 20, 0, """Chaque matin, une juriste cherche une clause dans trois
        cents pages. Elle y passe deux heures. Regardez la même recherche ici."""),
    ('La question', 60, 25, """Je pose sa question du jour : quel est le délai de résiliation ?
        Le moteur lit le contrat, choisit trois passages, et répond : trois mois.
        Dessous, il donne la page. Je clique, et voici la phrase, surlignée.
        Elle vérifie en dix secondes."""),
    ('Le refus', 30, 10, """Maintenant, une question que le contrat ne traite pas.
        Il répond qu'il ne trouve pas, et il s'arrête là. Il n'invente rien."""),
    ('La mesure', 40, 0, """Sur cent questions écrites avant de commencer, il en réussit
        quatre-vingt-deux, à huit points près. Une simple recherche par mots en réussit
        soixante et une. Le gain vient des embeddings, du découpage, et d'une architecture
        en cinq pièces qui mélange deux classements avant de choisir. J'ai aussi essayé
        trois autres découpages, deux autres modèles, et une version sans mélange,
        dont je peux vous montrer les résultats, un par un, si vous le voulez. Il y a
        aussi un réglage de la longueur des passages, que j'ai fait varier de deux cents
        à mille mots, et une seconde manière de noter les réponses, avec un autre modèle."""),
    ('La suite', 30, 0, """Son défaut : les tableaux. Un échec sur trois vient de là.
        C'est mon prochain travail, et je sais déjà comment le mesurer."""),
]

total = 0
for nom, prevu, silence, texte in TEXTE:
    mots = texte.split()
    duree = len(mots) * 60 / VITESSE + silence
    total += duree
    metier = sorted({m.strip('.,:;?').lower().rstrip('s') for m in mots} & METIER)
    alerte = 'trop long' if duree > prevu * 1.1 else ''
    print(f'{nom:12} {len(mots):3} mots {duree:4.0f} s sur {prevu}  {alerte} {" ".join(metier)}')
print(f'total : {total:.0f} s sur 180')
```
:::

Quatre parties tiennent largement. « La mesure » déborde : 106 mots, 49 secondes au lieu de 40, et deux mots de métier. Ce n'est pas un hasard : c'est la partie dont on est le plus fier. Les réglages essayés et la seconde manière de noter vont dans un écran de réserve.

Le total fait 135 secondes sur 180. Ne remplis pas ce qui reste. En vrai, une page met du temps à s'ouvrir, quelqu'un tousse, et tu respires. Mesure aussi ta vraie vitesse : lis le texte à voix haute avec un chronomètre, et change la première ligne du programme.

:::point id=P1 type=nombre reponse="315"
Trois minutes en tout, dont 45 secondes où l'écran parle seul. Tu dis 140 mots par minute. Combien de mots écris-tu ?
:::

## Deux publics {#S3}

:::attention
Le choix des preuves change, jamais les faits. Un défaut dit à l'ingénieur et caché à la directrice finit toujours par revenir, au pire moment.
:::

:::point id=P2 type=nombre reponse="24" unite="heures"
36 demandes par jour, qui passent de 5 à 3 minutes, pendant 20 jours. Combien d'heures gagne-t-on par mois ?
:::

## La démonstration en direct {#S4}

:::methode titre="La veille d'un direct"
1. Garde le moins d'étapes possible.
2. Essaie chaque question dix fois. Une seule erreur, et tu en changes.
3. Enregistre une prise complète, et garde-la sur l'appareil.
4. Prépare la question qui doit être refusée.
5. Écris ta phrase pour le jour où la réponse est fausse.
:::

:::point id=P3 type=nombre reponse="0.9025" forme=probabilite
Une démonstration a deux étapes en direct. Chacune marche avec une chance de 0,95, sans lien entre elles. Quelle est la chance que tout marche ?
:::

## Ce que tu as fait {#S5}

:::definition id=def-part titre="Ta part"
Ta part, dans un projet fait avec de l'aide, c'est ce que tu as décidé, ce que tu as vérifié, et ce que tu sais expliquer et refaire. Le nombre de lignes tapées n'en dit presque rien.
:::

:::point id=P4 type=nombre reponse="80" unite="%"
Un dépôt a 30 fichiers. Tu sais en expliquer 24, ligne par ligne. Quelle part, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi une erreur »"
On te demande une erreur que tu as faite sur ce projet. Que réponds-tu ?

--- solution ---

« Pendant deux semaines, mon score montait, et j'étais content. Puis j'ai relu les questions du test : j'en avais écrit la moitié en regardant les réponses du moteur. Elles étaient faites pour lui. J'ai écrit soixante questions neuves, sans rien lancer. Le score a perdu onze points. Depuis, les questions sont fixées avant, et un autre que moi en écrit une partie. » Une erreur, sa découverte, ce qui a changé. Celle-ci est inventée : prends la tienne, elle existe.
:::

## Récapitulatif {#S7}

:::resume
- Une personne, une question, un refus, un chiffre.
- Compte tes mots, coupe une idée entière.
- Mêmes faits, autres preuves.
- Moins d'étapes, et un enregistrement en secours.
- Ta part : décider, vérifier, expliquer.
:::

:::references
- [metr-developpeurs-ia] couvre : l'écart entre le temps que l'on croit gagner et le temps mesuré, quand un modèle aide à programmer. En anglais.
:::
