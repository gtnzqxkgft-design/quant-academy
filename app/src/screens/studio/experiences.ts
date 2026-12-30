// The experiments of the Studio: each one is a real program, run by the Python of the app, without a network. A question first, the
// program to change, then what to try. Every program is run by tests/python/studio.test.ts: what the screen says of it is true.

export interface Experience {
  id: string;
  theme: 'Comprendre un modèle' | 'Construire avec un modèle' | 'Mesurer' | 'Libre';
  titre: string;
  question: string;
  essais: string[];
  module: string | null;               // the module that explains it
  code: string;
}

export const EXPERIENCES: readonly Experience[] = [
  {
    id: 'mot-suivant', theme: 'Comprendre un modèle', titre: 'Le mot d\'après', module: 'IA-101',
    question: 'Comment écrire des phrases sans rien comprendre ? En comptant quel mot suit quel mot.',
    essais: [
      'Passe `chaleur` à 0.2, puis à 3. Laquelle des deux machines radote ?',
      'Ajoute deux phrases au texte. Le vocabulaire change-t-il ?',
      'Trouve, parmi les phrases jamais lues, une phrase correcte mais fausse.',
    ],
    code: `import random

texte = '''
la banque prête de l'argent au client prudent .
le client rend l'argent chaque mois .
la banque garde un risque chaque fois .
le risque coûte de l'argent à la banque .
un client prudent garde un peu d'argent .
la banque refuse un client sans revenu .
'''
chaleur = 1.0

# quel mot suit quel mot, et combien de fois
suite = {}
mots = texte.split()
for a, b in zip(mots, mots[1:]):
    suite.setdefault(a, {})
    suite[a][b] = suite[a].get(b, 0) + 1

h = random.Random(4)

def apres(mot):
    choix = suite[mot]
    poids = [n ** (1 / chaleur) for n in choix.values()]
    return h.choices(list(choix), poids)[0]

phrases = []
for essai in range(200):
    phrase = [h.choice(['la', 'le', 'un'])]
    while phrase[-1] != '.' and len(phrase) < 14:
        phrase.append(apres(phrase[-1]))
    phrases.append(' '.join(phrase))

print(*phrases[:6], sep='\\n')
neuves = [p for p in phrases if p not in texte]
print()
print('phrases différentes :', len(set(phrases)), 'sur 200')
print('jamais lues dans le texte :', len(set(neuves)))
`,
  },
  {
    id: 'pente', theme: 'Comprendre un modèle', titre: 'Descendre une pente', module: 'IA-301',
    question: 'Apprendre, pour une machine, c\'est descendre : un petit pas, puis on regarde la pente à nouveau.',
    essais: [
      'Passe `pas` à 0.9. De quel côté du fond le point tombe-t-il ?',
      'Essaie 1.05. Que devient l\'erreur ?',
      'Trouve le plus grand pas qui fait encore baisser l\'erreur.',
    ],
    code: `import matplotlib.pyplot as plt

pas = 0.1
x = -2.0

def erreur(x):
    return (x - 3) ** 2

def pente(x):
    return 2 * (x - 3)

vus, hauteurs, places = [], [], []
for tour in range(25):
    vus.append(tour)
    hauteurs.append(erreur(x))
    places.append(round(x, 1))
    x = x - pas * pente(x)

print('les premiers points :', places[:6])
print('au bout de 25 tours :', round(x, 3))
print('le fond est en 3')

plt.plot(vus, hauteurs)
plt.xlabel('tours')
plt.ylabel('erreur')
plt.title('La descente')
plt.show()
`,
  },
  {
    id: 'neurone', theme: 'Comprendre un modèle', titre: 'Un neurone apprend', module: 'IA-301',
    question: 'Deux nombres par client, une décision. Un seul neurone peut-il trouver la frontière ?',
    essais: [
      'Mets `tours` à 5. Combien d\'erreurs reste-t-il ?',
      'Remplace la règle cachée par `a * b > 0`. Le neurone y arrive-t-il encore ?',
      'Passe `pas` à 5, puis à 0.01. Compare les deux courbes.',
    ],
    code: `import math
import random
import matplotlib.pyplot as plt

tours = 60
pas = 0.5
h = random.Random(1)

# la règle que le neurone ne connaît pas
def regle(a, b):
    return 1 if a + 2 * b > 0.3 else 0

clients = []
for i in range(200):
    a, b = h.uniform(-1, 1), h.uniform(-1, 1)
    clients.append((a, b, regle(a, b)))

p, q, c = 0.0, 0.0, 0.0
pertes = []
for tour in range(tours):
    perte = 0
    for a, b, vrai in clients:
        dit = 1 / (1 + math.exp(-(p * a + q * b + c)))
        ecart = dit - vrai
        p = p - pas * ecart * a / 20
        q = q - pas * ecart * b / 20
        c = c - pas * ecart / 20
        perte = perte + ecart ** 2
    pertes.append(perte / len(clients))

bon = sum((p * a + q * b + c > 0) == (v == 1) for a, b, v in clients)
print('bonnes réponses :', bon, 'sur', len(clients))
print('ce qu\\'il a appris :', round(p, 2), round(q, 2), round(c, 2))

plt.plot(range(tours), pertes)
plt.xlabel('tours')
plt.ylabel('perte moyenne')
plt.show()
`,
  },
  {
    id: 'ou-exclusif', theme: 'Comprendre un modèle', titre: 'Un petit réseau', module: 'IA-401',
    question: 'L\'un ou l\'autre, mais pas les deux. Un neurone seul échoue. Et trois ensemble ?',
    essais: [
      'Mets `caches` à 1. Quelles réponses restent fausses ?',
      'Mets `caches` à 2, puis change la graine de `Random`. Le réseau réussit-il à chaque fois ?',
      'Change les réponses attendues dans `cas` : le « et », puis le « ou ».',
    ],
    code: `import math
import random
import matplotlib.pyplot as plt

caches = 3
pas = 3.0
h = random.Random(2)
cas = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]

def s(x):
    return 1 / (1 + math.exp(-x))

W = [[h.uniform(-1, 1) for k in range(3)] for j in range(caches)]
V = [h.uniform(-1, 1) for j in range(caches + 1)]

def calcule(x):
    z = [s(w[0] * x[0] + w[1] * x[1] + w[2]) for w in W]
    return z, s(sum(v * a for v, a in zip(V, z + [1])))

pertes = []
for tour in range(1500):
    perte = 0
    for x, vrai in cas:
        z, dit = calcule(x)
        perte = perte + (dit - vrai) ** 2
        d = (dit - vrai) * dit * (1 - dit)
        for j in range(caches):
            e = d * V[j] * z[j] * (1 - z[j])
            V[j] = V[j] - pas * d * z[j]
            for k, a in enumerate((x[0], x[1], 1)):
                W[j][k] = W[j][k] - pas * e * a
        V[caches] = V[caches] - pas * d
    if tour % 15 == 0:
        pertes.append(perte)

for x, vrai in cas:
    print(x, 'attendu', vrai, 'trouvé', round(calcule(x)[1], 2))

plt.plot([15 * k for k in range(len(pertes))], pertes)
plt.xlabel('tours')
plt.ylabel('perte')
plt.show()
`,
  },
  {
    id: 'attention', theme: 'Comprendre un modèle', titre: 'L\'attention à la main', module: 'IA-402',
    question: 'Dans « la banque refuse car elle doute », à quel mot renvoie « elle » ? Regarde où va l\'attention.',
    essais: [
      'Change les deux nombres de `elle`. L\'attention se déplace-t-elle ?',
      'Passe `force` à 5. Que devient l\'attention ?',
      'Ajoute un mot et ses deux nombres.',
    ],
    code: `import math
import matplotlib.pyplot as plt

# deux nombres inventés par mot :
# est-ce quelqu'un ? est-ce une action ?
mots = {
    'la': (0.1, 0.0),
    'banque': (2.0, 0.1),
    'refuse': (0.2, 1.8),
    'car': (0.0, 0.1),
    'elle': (1.6, 0.0),
    'doute': (0.1, 1.7),
}
question = 'elle'
force = 1

def parts(scores):
    e = [math.exp(force * s) for s in scores]
    return [x / sum(e) for x in e]

q = mots[question]
scores = [q[0] * m[0] + q[1] * m[1] for m in mots.values()]
attention = parts(scores)

for mot, part in zip(mots, attention):
    print(mot.ljust(8), round(100 * part), '%')

plt.bar(list(mots), [round(100 * a) for a in attention])
plt.ylabel('attention (%)')
plt.title('Que regarde « ' + question + ' » ?')
plt.show()
`,
  },
  {
    id: 'recherche', theme: 'Construire avec un modèle', titre: 'Retrouver le bon passage', module: 'IA-202',
    question: 'Avant de répondre, un assistant sérieux cherche. Un mot rare compte plus qu\'un mot partout.',
    essais: [
      'Demande « date du remboursement ». Pourquoi la page 4 est-elle ratée ?',
      'Demande « quel est le salaire du directeur ». Un passage sort premier quand même.',
      'Choisis un score sous lequel il vaut mieux se taire, et ajoute la condition.',
    ],
    code: `import math

passages = {
    'p. 4': 'le prêt est à rembourser en cinq ans',
    'p. 7': 'le taux du prêt est fixe à quatre pour cent',
    'p. 9': 'la garantie du prêt est un immeuble',
    'p. 12': 'la direction prévoit un nouveau bureau',
}
question = "quelle est la garantie du prêt"

def mots(t):
    return t.lower().split()

def rarete(mot):
    n = sum(mot in mots(p) for p in passages.values())
    return math.log(1 + len(passages) / (1 + n))

def score(p):
    commun = set(mots(question)) & set(mots(p))
    return sum(rarete(m) for m in commun)

rang = sorted(passages, key=lambda k: -score(passages[k]))
for page in rang:
    print(round(score(passages[page]), 2), page, passages[page])

print()
print('réponse à chercher', rang[0])
`,
  },
  {
    id: 'agent', theme: 'Construire avec un modèle', titre: 'Un agent en vingt lignes', module: 'IA-204',
    question: 'Observer, choisir un outil, agir, recommencer. Ici, le « modèle » est une simple règle : la boucle, elle, est vraie.',
    essais: [
      'Mets `budget` à 2. L\'agent a-t-il le temps de finir ?',
      'Ajoute un outil `mail`, puis décide s\'il a le droit de l\'utiliser seul.',
      'Retire `achats` des comptes. L\'agent sait-il quoi faire d\'une panne ?',
    ],
    code: `budget = 6

comptes = {'ventes': 1200, 'achats': 900}

def lire(nom):
    return comptes[nom]

def calculer(a, b):
    return a - b

# le « modèle » : une règle qui choisit la prochaine action
def modele(etat):
    if 'ventes' not in etat:
        return 'lire', ['ventes']
    if 'achats' not in etat:
        return 'lire', ['achats']
    if 'marge' not in etat:
        return 'calculer', [etat['ventes'], etat['achats']]
    return 'fini', []

etat = {}
for etape in range(1, budget + 1):
    outil, args = modele(etat)
    print(etape, outil, *args)
    if outil == 'fini':
        break
    if outil == 'lire':
        etat[args[0]] = lire(*args)
    else:
        etat['marge'] = calculer(*args)

print('réponse :', etat.get('marge', 'pas le temps de finir'))
`,
  },
  {
    id: 'fiabilite', theme: 'Mesurer', titre: 'Dix étapes à 95 %', module: 'IA-204',
    question: 'Chaque étape réussit 95 fois sur 100. Et les dix à la suite ?',
    essais: [
      'Trouve la réussite par étape qu\'il faut pour finir 9 fois sur 10.',
      'Passe `reprises` à 1. Que gagne-t-on ?',
      'Compare 5 étapes et 20 étapes.',
    ],
    code: `import matplotlib.pyplot as plt

p = 0.95
etapes = 10
reprises = 0

# une étape ratée peut être refaite
une = 1 - (1 - p) ** (1 + reprises)
print('une étape :', round(100 * une, 1), '%')
print('toutes :', round(100 * une ** etapes, 1), '%')

n = list(range(1, 31))
plt.plot(n, [100 * une ** k for k in n])
plt.xlabel('étapes')
plt.ylabel('réussite (%)')
plt.title('La chaîne casse quelque part')
plt.show()
`,
  },
  {
    id: 'mieux', theme: 'Mesurer', titre: 'Vraiment mieux ?', module: 'IA-203',
    question: 'La version B gagne de 6 points sur 50 questions. Progrès, ou coup de chance ?',
    essais: [
      'Passe `questions` à 1000. L\'intervalle contient-il encore zéro ?',
      'Donne la même force aux deux versions. L\'écart observé est-il nul ?',
      'Combien de questions faut-il pour ne plus hésiter sur 6 points ?',
    ],
    code: `import random
import matplotlib.pyplot as plt

questions = 50
force_a, force_b = 0.70, 0.76
h = random.Random(5)

a = [h.random() < force_a for i in range(questions)]
b = [h.random() < force_b for i in range(questions)]
duels = [y - x for x, y in zip(a, b)]
vu = 100 * sum(duels) / questions
print('écart observé :', round(vu, 1), 'points')

# on retire les questions au hasard, mille fois
ecarts = []
for essai in range(1000):
    t = h.choices(duels, k=questions)
    ecarts.append(100 * sum(t) / questions)

ecarts.sort()
print('95 fois sur 100, entre', round(ecarts[25], 1),
      'et', round(ecarts[974], 1))
print('zéro est dedans' if ecarts[25] <= 0 <= ecarts[974]
      else 'zéro est dehors')

plt.hist(ecarts, bins=20)
plt.xlabel('écart entre B et A (points)')
plt.show()
`,
  },
  {
    id: 'libre', theme: 'Libre', titre: 'Page blanche', module: null,
    question: 'Ton programme, tes règles. Il est gardé sur cet appareil.',
    essais: ['Recopie une expérience et change-la.', 'Trace une courbe avec `plt.plot`.', 'Écris le prédicteur de mots sans regarder.'],
    code: `import matplotlib.pyplot as plt

x = list(range(11))
y = [k ** 2 for k in x]
print(y)

plt.plot(x, y)
plt.show()
`,
  },
];

export const experienceOf = (id: string | undefined): Experience => EXPERIENCES.find((one) => one.id === id) ?? EXPERIENCES[0]!;
