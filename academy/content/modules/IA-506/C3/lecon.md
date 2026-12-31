## Une règle posée sur la couche {#S1}

:::presentation
Un réseau transforme une phrase en listes de nombres, couche après couche. On peut y chercher une information avec un petit programme, la sonde. Tu apprends à la régler, à vérifier qu'elle ne récite pas, puis à séparer deux questions : l'information est-elle là, et le modèle s'en sert-il ?
:::

:::objectifs
- Entraîner une sonde, et lire sa note.
- Entraîner son témoin, et calculer sa sélectivité.
- Séparer « lisible » et « utilisé ».
- Effacer une direction, et mesurer ce que la sortie perd.
:::

## Entraîner une sonde {#S2}

:::definition id=def-sonde titre="Sonde linéaire"
On gèle le modèle : ses poids ne bougent plus. Pour chaque exemple, on relève les nombres $h$ d'une couche, ses activations. Une sonde linéaire, ou droite, calcule le score $w \cdot h + b$, où $w \cdot h$ est la somme des produits terme à terme. Elle répond « oui » si le score est positif. Seuls $w$ et $b$ sont appris.
:::

:::methode titre="Un pas de réglage"
1. Calculer l'erreur $e$ : la vraie réponse, 1 ou 0, moins la chance donnée à « oui ». Dans la version la plus simple, on retire la réponse elle-même, 1 ou 0.
2. Ajouter $e \times h$ aux poids $w$.
3. Ajouter $e$ au seuil $b$.
4. Passer à l'exemple suivant, et refaire plusieurs passages sur toutes les données.
:::

La note se mesure sur des exemples que la sonde n'a pas vus. Elle se compare à une règle paresseuse, qui donne à chaque fois la réponse la plus fréquente.

:::point id=P1 type=nombre reponse="7"
La couche vaut $(3, 1)$. La sonde a les poids $(2, 4)$ et le seuil $-3$. Quel est son score ?
:::

:::propriete id=prop-droite titre="Ce qu'une sonde droite ne lit pas"
Si la réponse est « oui » pour $(1, 0)$ et $(0, 1)$, et « non » pour $(0, 0)$ et $(1, 1)$, aucune sonde droite ne réussit les quatre cas.
:::

:::demonstration de=prop-droite
Les deux « oui » demandent $w_1 + b > 0$ et $w_2 + b > 0$. En les ajoutant : $w_1 + w_2 + 2b > 0$. Les deux « non » demandent $b \le 0$ et $w_1 + w_2 + b \le 0$. En les ajoutant : $w_1 + w_2 + 2b \le 0$. Les deux résultats se contredisent.
:::

L'information est pourtant entièrement dans la couche. L'échec d'une sonde droite ne prouve donc pas une absence.

## La tâche témoin {#S3}

:::definition id=def-temoin titre="Tâche témoin et sélectivité"
Pour chaque mot du vocabulaire, on tire au hasard une étiquette parmi celles de la vraie tâche, avec les mêmes fréquences. On la garde dans toutes les phrases. On règle une sonde identique sur ces étiquettes. La sélectivité est la réussite sur la vraie tâche, moins la réussite sur le témoin.
:::

Pourquoi les mêmes étiquettes et les mêmes fréquences ? Au hasard, on réussit 50 % avec deux étiquettes équilibrées, et 2 % avec cinquante. Si les deux tâches n'ont pas le même niveau du hasard, l'écart mélange ce niveau et la mémoire.

Voici l'expérience entière, sur quatre mots inventés. Chaque mot a deux nombres, et le premier change un peu d'une phrase à l'autre. La petite sonde reçoit ces deux nombres. La grande reçoit aussi leur produit. Le témoin est un tirage possible : deux 1 et deux 0, comme dans la vraie tâche.

:::python
```python
mots = {'chat': (1, 1), 'table': (1, -1),
        'mange': (-1, 1), 'dort': (-1, -1)}
vraie = {'chat': 1, 'table': 1, 'mange': 0, 'dort': 0}    # 1 : un nom
temoin = {'chat': 1, 'table': 0, 'mange': 0, 'dort': 1}   # tiré une fois par mot

def couche(mot, phrase, grande):
    x, y = mots[mot]
    x = x * phrase                      # le contexte change le premier nombre
    return (x, y, x * y) if grande else (x, y)

def reponse(w, b, h):
    return int(sum(p * z for p, z in zip(w, h)) + b > 0)

def regler(data, tours=20):
    w, b = [0] * len(data[0][0]), 0
    for t in range(tours):
        for h, y in data:
            e = y - reponse(w, b, h)
            w = [p + e * z for p, z in zip(w, h)]
            b = b + e
    return w, b

def note(etiquettes, grande):
    appris = [(couche(m, 1, grande), etiquettes[m]) for m in mots]
    test = [(couche(m, 2, grande), etiquettes[m]) for m in mots]
    w, b = regler(appris)
    justes = sum(reponse(w, b, h) == y for h, y in test)
    return 100 * justes / len(test)

for nom, grande in (('petite', False), ('grande', True)):
    a, c = note(vraie, grande), note(temoin, grande)
    print(nom, ': vraie', a, ' témoin', c, ' sélectivité', a - c)
```
:::

Les deux sondes réussissent la vraie tâche à 100 %. La petite tombe à 50 % au témoin : sa sélectivité est de 50 points. La grande réussit aussi le témoin à 100 % : sa sélectivité est nulle. Sa note parfaite sur la vraie tâche ne permet donc pas de séparer lecture et mémoire. Avec quatre mots, ce n'est qu'une maquette ; le mécanisme est le même en grand.

Hewitt et Liang ont proposé ces témoins en 2019. Voici deux sondes qui cherchent la nature des mots dans ELMo, un modèle de langue. Les chiffres viennent d'une page de synthèse, pas du tableau d'origine.

| Sonde | Vraie tâche | Témoin | Sélectivité |
|---|---|---|---|
| Grande | 97,3 % | 92,8 % | 4,5 points |
| Petite | 97,2 % | 80,6 % | 16,6 points |

Les deux notes sont presque égales. La grande sonde sait aussi presque tout réciter : sa réussite renseigne moins sur la couche.

:::attention
Le témoin mesure la mémoire des mots seulement si les mots du test ont été vus à l'entraînement. Sinon, il tombe au niveau du hasard pour toute sonde, même énorme.
:::

:::point id=P2 type=nombre reponse="22"
Une sonde réussit à 92 % sur la vraie tâche, et à 70 % sur le témoin. Quelle est sa sélectivité, en points ?
:::

## Lisible ne veut pas dire utilisé {#S4}

:::propriete id=prop-aveugle titre="Une sortie aveugle"
Supposons que la sortie du modèle soit $v \cdot h$. Si on déplace la couche de $t$ fois $w$, la sortie change de $t \times (v \cdot w)$. Si $v$ et $w$ sont perpendiculaires, elle ne change pas.
:::

:::demonstration de=prop-aveugle
La nouvelle sortie vaut $v \cdot (h + t\,w) = v \cdot h + t\,(v \cdot w)$. On retire l'ancienne, $v \cdot h$. Il reste $t\,(v \cdot w)$, qui est nul dès que $v \cdot w = 0$.
:::

La réussite de la sonde n'apparaît nulle part dans cette formule. Une sonde parfaite peut lire une direction que la suite du modèle ignore.

Un vrai réseau n'est pas une simple somme. Un étage peut être éteint pour une phrase et allumé pour une autre. On mesure donc l'effet sur beaucoup de phrases.

:::point id=P3 type=nombre reponse="3"
La sortie a les poids $(5, -1)$. On fait un pas dans la direction $(1, 2)$. De combien la sortie change-t-elle ?
:::

:::exemple titre="La direction agit, l'information non"
La couche vaut $h$ = (âge, revenu), et les deux montent souvent ensemble. Une sonde réglée sur l'âge a pris $w = (1, 1)$. La sortie a les poids $v = (0, 1)$. On pousse la couche d'un pas dans la direction $w$. Le modèle se sert-il de l'âge ?

--- solution ---

La sortie change de $1 \times 0 + 1 \times 1 = 1$. Elle dépend donc de cette direction. Mais si on change l'âge seul, elle change de $0$. Si on change le revenu seul, elle change de $1$. Le modèle n'utilise que le revenu. La sonde lisait l'âge à travers une information liée.
:::

:::attention
Pousser une direction prouve que la réponse dépend de cette direction. Pour parler de l'information elle-même, il faut la changer seule, en gardant fixes les informations qui lui sont liées.
:::

## Effacer une direction {#S5}

:::propriete id=prop-effacer titre="Effacer ce que lit une sonde"
Pour une sonde sans seuil, de poids $w$ non tous nuls, on pose $t = \frac{w \cdot h}{w \cdot w}$. La couche $h' = h - t\,w$ a un score nul.
:::

:::demonstration de=prop-effacer
$w \cdot h' = w \cdot h - t\,(w \cdot w)$. Or $t\,(w \cdot w) = w \cdot h$, par le choix de $t$. La différence est donc nulle.
:::

:::point id=P4 type=nombre reponse="5"
La sonde lit $(1, 1)$, sans seuil. La couche vaut $(7, 3)$. Combien de fois faut-il retirer $w$ pour que le score tombe à zéro ?
:::

:::exemple titre="Quand l'effacement ne suffit pas"
La couche vaut $(x, 3x)$, et la sortie est la somme des deux nombres. La sonde lit le premier. On efface sa direction. Que reste-t-il ?

--- solution ---

La couche devient $(0, 3x)$. La sonde lit zéro. La sortie passe de $4x$ à $3x$ : il en reste 75 %. Une sonde neuve retrouve $x$ dans le second nombre. L'effacement a vidé une direction, pas l'information.
:::

:::methode titre="Passer de « là » à « utilisé »"
1. Régler une petite sonde, et noter la règle paresseuse.
2. Régler son témoin, et calculer la sélectivité. Conclusion possible : l'information est lisible.
3. Effacer la direction, et mesurer la perte du modèle.
4. Effacer des directions au hasard, et comparer les pertes. Conclusion possible : la réponse dépend de cette direction.
5. Changer l'information seule, en gardant fixes celles qui lui sont liées : l'âge, à revenu égal. Si la réponse suit, on peut dire que le modèle s'en sert, sur les cas essayés.
6. Si rien ne change à l'étape 3, régler une sonde neuve sur la couche effacée, pour chercher une copie.
:::

## Comme en entretien {#S6}

:::exemple titre="« Le modèle connaît la région du client »"
Cas inventé. Une sonde retrouve la région à 91 %. Son témoin fait 60 %. Direction effacée, le modèle de crédit perd 2 points de réussite. Avec une direction au hasard, il en perd 2 aussi. Que dis-tu au comité ?

--- solution ---

Le raisonnement suit trois questions. La région est-elle lisible ? Oui, avec 31 points de sélectivité. La perte est-elle propre à cette direction ? Non, le hasard fait autant. Peut-on conclure que la région ne sert pas ? Pas encore, car une copie peut exister ailleurs.

En deux phrases : « La région est lisible dans cette couche, mais nous n'avons pas de preuve que la décision en dépende. Avant de l'écrire, je cherche une copie avec une sonde neuve, et je compare les décisions quand on change seulement la région. »
:::

## Récapitulatif {#S7}

:::resume
- Une sonde se règle sur un modèle gelé.
- Sa note se compare à une règle paresseuse et à un témoin.
- Le témoin tire une étiquette au hasard par mot.
- Sélectivité : vraie tâche moins témoin.
- L'échec d'une sonde ne prouve pas une absence.
- Pousser une direction ne prouve pas que l'information sert.
- Un effacement se compare à une direction au hasard.
:::

:::references
- [hewitt-liang-2019] couvre : les tâches témoins à réponses tirées au hasard, et la sélectivité. En anglais.
- [hewitt-pdf-2019] couvre : la comparaison des deux couches d'ELMo, avec 31,4 et 26,0 de sélectivité pour une des sondes. En anglais.
:::
