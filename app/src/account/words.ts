// What the account says on screen: short French sentences, no technical word.

import { onlyHere, type Unsaved } from '../store/unsaved';
import { capitalize, plural } from '../ui/format';
import { lastDone } from '../ui/Unsaved';
import type { AccountProblem } from './engine';
import type { Trouble } from './store';

const T = '\u202f';                                // thin space before « : ; ? ! »

export const PROBLEMS: Record<AccountProblem, string> = {
  offline: 'Pas de connexion. Vérifie le réseau, puis réessaie.',
  sans_reponse: 'Pas de réponse. Si le reste d\'Internet marche chez toi, réessaie dans quelques minutes.',
  service: 'Le compte en ligne ne marche pas pour le moment. Réessaie dans quelques minutes.',
  identifiants: 'Cette adresse et ce mot de passe ne vont pas ensemble. Vérifie les deux.',
  non_active: `Ce compte n'a pas été activé. Crée-le avec ton code d'activation.`,
  trop_d_essais: 'Trop d\'essais à la suite. Attends quelques minutes, puis réessaie.',
  code: 'Ce code d\'activation n\'est pas le bon. Vérifie-le signe par signe.',
  email: 'Cette adresse e-mail n\'est pas complète.',
  mot_de_passe: 'Choisis un mot de passe de 10 caractères au moins.',
  mot_de_passe_vide: 'Écris ton mot de passe.',
  mot_de_passe_long: 'Ce mot de passe est trop long. Choisis-en un de 70 caractères au plus.',
  email_pris: 'Un compte existe déjà avec cette adresse.',
  complet: 'Le nombre de comptes prévu pour cette app est atteint.',
  compte_inconnu: 'Aucun compte n\'existe avec cette adresse.',
  attente: `Tout n'est pas encore enregistré en ligne${T}: rien n'a été effacé. Réessaie quand le réseau est là.`,
  en_cours: 'Un enregistrement est déjà en cours.',
};

/** 'à l'instant', 'il y a 2 min', 'il y a 3 h', 'le 21 décembre à 14 h 05'. */
export function agoText(iso: string, now: Date): string {
  const then = new Date(iso);
  const minutes = Math.floor((now.getTime() - then.getTime()) / 60_000);
  if (minutes < 1) return 'à\u00a0l\'instant';
  if (minutes < 60) return `il y a ${minutes}\u00a0min`;
  if (minutes < 24 * 60) return `il y a ${Math.floor(minutes / 60)}\u00a0h`;
  const day = new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'long' }).format(then);
  return `le ${day} à ${then.getHours()} h ${String(then.getMinutes()).padStart(2, '0')}`;
}

/** What this device could not write: nothing; events that are only in the open page; events that are online but not
 * here; or what it should have received. */
export type Room = 'ok' | 'page' | 'en_ligne' | 'reception';

export function roomOf(state: Unsaved): Room {
  if (state.events.length === 0) return state.full ? 'reception' : 'ok';
  return onlyHere(state).length > 0 ? 'page' : 'en_ligne';
}

export interface AccountView {
  waiting: { all: number; answers: number };   // not online yet, the events this device could not write included
  refused: number;
  saved_at: string | null;
  checked_at: string | null;
  trouble: Trouble | null;
  room: Room;
}

export type Tone = 'ok' | 'wait' | 'off';

/** The state of the backup, in one sentence. */
export function statusWords(view: AccountView, online: boolean, busy: boolean, now: Date): { tone: Tone; text: string } {
  const { all, answers } = view.waiting;
  const several = answers > 1;
  const never = view.checked_at === null;                    // no complete exchange with the account yet
  const kept = `${plural(view.refused, 'élément')} ${view.refused > 1 ? 'restent' : 'reste'} seulement sur cet appareil`;
  if (view.room === 'page' && !(busy && online)) {
    const [what, verb] = lastDone(answers);
    return { tone: 'off', text: `${capitalize(what)} ${verb} ni sur cet appareil, ni en ligne. Ne ferme pas l'app.` };
  }
  if (view.room === 'en_ligne') return { tone: 'off', text: `Cet appareil n'a plus de place${T}: tes dernières réponses sont en ligne, dans ton compte, mais pas ici.` };
  if (!online) {
    if (all === 0 && never) return { tone: 'off', text: `Hors connexion${T}: l'échange avec ton compte se fera au retour du réseau.` };
    if (all === 0) return { tone: 'off', text: view.refused > 0 ? `Hors connexion. ${kept}.` : 'Hors connexion. Tout ce que tu as fait sur cet appareil est déjà enregistré en ligne.' };
    return {
      tone: 'off',
      text: `Hors connexion${T}: ${answers === 0 ? 'tes derniers changements partiront' : several ? `tes ${plural(answers, 'réponse')} partiront` : 'ta réponse partira'} au retour du réseau.`,
    };
  }
  if (view.trouble !== null && !busy) {
    if (all === 0 && never) return { tone: 'off', text: 'L\'enregistrement en ligne ne marche pas pour le moment. Un nouvel essai se fera tout seul.' };
    return {
      tone: 'off',
      text: `L'enregistrement en ligne ne marche pas pour le moment. ${all === 0 ? 'Tes prochaines réponses' : answers === 0 ? 'Tes derniers changements' : several ? `Tes ${plural(answers, 'réponse')}` : 'Ta réponse'} ${answers === 1 && all > 0 ? 'reste' : 'restent'} sur cet appareil, un nouvel essai se fera tout seul.`,
    };
  }
  if (busy && never) return { tone: 'wait', text: 'Premier enregistrement en cours…' };
  if (busy && all > 0) return { tone: 'wait', text: 'Enregistrement en cours…' };
  if (view.room === 'reception') return { tone: 'off', text: `Cet appareil n'a plus de place${T}: il ne peut pas recevoir toute ta progression. Libère de la place, puis choisis «\u00a0Enregistrer maintenant\u00a0».` };
  if (all > 0) return { tone: 'wait', text: answers === 0 ? 'Derniers changements en attente d\'envoi' : `${plural(answers, 'réponse')} en attente d'envoi` };
  if (never || view.saved_at === null) return { tone: 'wait', text: 'Pas encore enregistré en ligne' };
  if (view.refused > 0) return { tone: 'off', text: `Presque tout est enregistré en ligne${T}: ${kept}.` };
  return { tone: 'ok', text: `Tout est enregistré en ligne, ${agoText(view.saved_at, now)}` };
}
