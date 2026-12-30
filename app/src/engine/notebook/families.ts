// What the teacher says of an error that comes back in several notions: the families of academy/content/erreurs.toml (a test
// checks that each one is known there), said to the student, with one gesture that avoids it.

export interface Conseil { titre: string; geste: string }

export const CONSEILS: Readonly<Record<string, Conseil>> = {
  calcul: { titre: 'Les calculs', geste: 'Refais l\'opération dans l\'autre sens avant de valider.' },
  signe: { titre: 'Les signes', geste: 'Entoure le signe de chaque terme avant de le déplacer ou de le développer.' },
  priorite: { titre: 'L\'ordre des opérations', geste: 'Écris une ligne par opération, en commençant par la parenthèse la plus profonde.' },
  fraction: { titre: 'Les fractions', geste: 'Écris le dénominateur commun avant de toucher aux numérateurs.' },
  puissance: { titre: 'Les puissances', geste: 'Demande-toi sur quoi porte l\'exposant : le nombre seul, ou tout ce qui est entre parenthèses ?' },
  racine: { titre: 'Les racines', geste: 'Élève ton résultat au carré : retombes-tu sur le nombre de départ ?' },
  inegalite: { titre: 'Les inégalités', geste: 'Multiplier ou diviser par un nombre négatif retourne le sens : cherche ce moment.' },
  enonce: { titre: 'La lecture de l\'énoncé', geste: 'Relis la question une fois le calcul fini : as-tu répondu à ce qui est demandé ?' },
  unite: { titre: 'Les unités et les échelles', geste: 'Écris l\'unité à côté de chaque nombre, jusqu\'au résultat.' },
  forme: { titre: 'La forme demandée', geste: 'Vérifie l\'arrondi, l\'unité et la forme demandés avant de valider.' },
  syntaxe: { titre: 'L\'écriture en Python', geste: 'Lis la ligne citée par le message, puis celle juste au-dessus.' },
  type: { titre: 'Les types en Python', geste: 'Affiche `type(…)` de la valeur qui surprend.' },
  logique: { titre: 'Le déroulement d\'un programme', geste: 'Suis le programme sur papier avec deux tours de boucle.' },
  donnees: { titre: 'La lecture des données', geste: 'Regarde les premières lignes et compte les valeurs manquantes avant de calculer.' },
  vocabulaire: { titre: 'Les mots de la finance', geste: 'Dis la définition à voix haute avant de choisir.' },
};
