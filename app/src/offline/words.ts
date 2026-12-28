// What « Moi » says of the courses kept on this device: short French sentences, no technical word, no promise.

import { WITH_ACCOUNT } from '../account/config';
import { agoText, type Tone } from '../account/words';
import { plural } from '../ui/format';
import type { CoursesState, CoursesTrouble, CoursesWait } from './courses';

const T = '\u202f';                                // thin space before « : ; ? ! »
const NBSP = '\u00a0';

/** '3,9 Mo', '24 Mo'; never 0 for something. */
export function megabytes(bytes: number): string {
  const value = bytes / 1_000_000;
  if (value < 0.1) return `moins de 0,1${NBSP}Mo`;
  return `${value.toLocaleString('fr-FR', { maximumFractionDigits: value < 10 ? 1 : 0 })}${NBSP}Mo`;
}

/** '4,1 sur 6,4 Mo' */
export const share = (here: number, total: number): string => `${here === 0 ? '0' : megabytes(here).replace(`${NBSP}Mo`, '')} sur ${megabytes(total)}`;

const TROUBLES: Record<Exclude<CoursesTrouble, 'place'>, string> = {
  offline: 'Pas de réseau. Le téléchargement reprend quand il revient, si l\'app est ouverte.',
  sans_reponse: 'Le site des cours ne répond pas. L\'app réessaie toute seule tant qu\'elle est ouverte.',
  partie: 'Une partie des cours n\'est pas arrivée comme prévu. L\'app réessaie toute seule tant qu\'elle est ouverte.',
  page: 'Le réseau a répondu autre chose que les cours, sans doute une page de connexion ou de blocage. Rien n\'a été remplacé ici. Essaie avec un autre réseau, ou plus tard.',
};

const WAITS: Record<CoursesWait, string> = {
  economie: `Ton appareil économise les données${T}: l'app attend que tu appuies sur le bouton.`,
  lent: `Le réseau est très lent${T}: l'app attend un meilleur réseau, ou que tu appuies sur le bouton.`,
  mobile: `Tu es sur le réseau mobile${T}: l'app attend un autre réseau, ou que tu appuies sur le bouton.`,
};

export interface CoursesView {
  tone: Tone;
  text: string;                                    // the state, in one sentence
  more: string;                                    // what goes with it: how much, why, since when
  button: string;
  done: boolean;                                   // nothing is missing, the app included
}

function reason(state: CoursesState): string {
  if (state.trouble === 'place') {
    return `Cet appareil n'a plus assez de place${T}: libère ${state.short > 0 ? `environ ${Math.ceil(state.short / 1_000_000)}${NBSP}Mo` : 'de la place'}, puis réessaie. Ce qui est déjà là reste, tes réponses aussi.`;
  }
  if (state.trouble !== null) return TROUBLES[state.trouble];
  if (state.wait !== null) return WAITS[state.wait];
  if (!state.app) return 'L\'app elle-même n\'y est pas encore. Laisse l\'app ouverte avec du réseau, puis reviens voir ici.';
  return 'Le reste se télécharge tout seul quand l\'app est ouverte avec du réseau.';
}

export function coursesWords(state: CoursesState, now: Date): CoursesView {
  const { total, here, older } = state;
  const button = state.trouble !== null ? 'Réessayer' : 'Garder tous les cours';
  if (!state.possible) {
    return { tone: 'off', done: false, button, text: 'Ce navigateur ne peut pas garder les cours. Ouvre l\'app dans un autre navigateur, et pas en navigation privée.', more: '' };
  }
  const left = `Il reste ${megabytes(state.left)} à télécharger.`;
  if (total > 0 && here === total) {
    const checked = state.checked_at === null ? '' : ` Vérifiés ${agoText(state.checked_at, now)}.`;
    const missed = state.busy || state.trouble === null || state.trouble === 'offline' ? '' : ` Au dernier essai, le site des cours n'a pas répondu comme prévu${T}: une version plus récente existe peut-être.`;
    const next = state.next ? ' Ferme l\'app et ouvre-la de nouveau pour voir ce qui a changé.' : '';
    const unseen = state.app && state.behind ? ' D\'ici là, un cours nouveau ou corrigé peut ne pas s\'afficher.' : '';
    const more = `${plural(total, 'chapitre')}, ${megabytes(state.size)}.${checked}${missed}${next}${unseen}`;
    if (!state.app || state.behind) {
      return {
        tone: 'wait', done: false, button: 'Vérifier maintenant', more,
        text: `Les cours sont sur cet appareil, mais pas encore ${state.app ? 'la dernière version de l\'app' : 'l\'app elle-même'}. Laisse l'app ouverte avec du réseau, puis reviens voir ici.`,
      };
    }
    const { on, here: some, total: all } = state.python;
    if (on && some < all) {
      return {
        tone: state.busy ? 'wait' : 'off', done: false, button,
        text: 'Les cours sont sur cet appareil, mais pas encore Python, qui lance tes programmes.',
        more: `Python${T}: ${share(some, all)}. ${state.busy ? 'Tu peux continuer à travailler.' : reason(state)}`,
      };
    }
    return { tone: 'ok', done: true, button: 'Vérifier maintenant', more, text: 'Tous les cours sont sur cet appareil. Tu peux les ouvrir sans réseau.' };
  }
  const open = here + older;                        // an older version opens too
  if (state.busy) {
    const work = `${left} Tu peux continuer à travailler.`;
    const text = total === 0 ? 'L\'app regarde quels cours il manque…'
      : open === total ? `Tous les cours sont sur cet appareil. L'app cherche la dernière version de ${plural(older, 'chapitre')}.`
      : state.trouble !== null ? `Nouvel essai en cours${T}: ${plural(open, 'chapitre')} sur ${total} pour le moment.`
      : state.coming ? `Les cours arrivent${T}: ${plural(open, 'chapitre')} sur ${total}.`
      : `L'app demande les cours qui manquent${T}: ${plural(open, 'chapitre')} sur ${total} pour le moment.`;
    return { tone: 'wait', done: false, button, text, more: total === 0 ? '' : state.coming ? `${work} Si le réseau coupe, ce qui est arrivé reste.` : work };
  }
  if (total === 0) return { tone: 'off', done: false, button, text: 'Les cours ne sont pas encore sur cet appareil.', more: reason(state) };
  if (open === total) {
    const several = older > 1;
    return {
      tone: 'off', done: false, button,
      text: `Tous les cours sont sur cet appareil, mais ${plural(older, 'chapitre')} ${several ? 'ont' : 'a'} une version plus récente. Celle d'ici marche aussi.`,
      more: `${left} ${reason(state)}`,
    };
  }
  return {
    tone: 'off', done: false, button,
    text: open === 0 ? 'Les cours ne sont pas encore sur cet appareil.' : `${plural(open, 'chapitre')} sur ${total} ${open > 1 ? 'sont' : 'est'} sur cet appareil.`,
    more: `${left} ${reason(state)}`,
  };
}

/** What the browser says it will do with them. */
export function keptWords(persisted: boolean | null, safariTab: boolean): string {
  if (safariTab) {
    return `Sur iPhone et iPad, Safari peut tout effacer après sept jours sans ouvrir l'app. Ajoute-la à l'écran d'accueil, ouvre-la de là avec du réseau, et regarde ici si les cours y sont${T}: c'est une copie à part, ${WITH_ACCOUNT ? 'où ta progression arrive par ton compte' : 'sans ta progression. «\u00a0Sauvegarde\u00a0», plus bas sur cette page, sert à l\'y porter'}.`;
  }
  return persisted === true ? 'Ce navigateur s\'engage à ne pas les effacer pour faire de la place.'
    : 'Ce navigateur peut les effacer si la place manque. Avant de partir, reviens voir ici.';
}
