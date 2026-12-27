// The account on « Aujourd'hui » (main bundle, so small): one discreet line that leads to « Mon compte ».
//   - no account and at least one answer (or a chapter set aside): the progress is only on this device; the line can
//     be closed for good;
//   - session over, or a question about another account waiting: said until it is settled, it stops the backup;
//   - first opening of the app: an account may already hold the goal and the progress.
// An app built without an online service (config.ts) shows none of them.

import { useState } from 'react';
import { Link } from 'wouter';
import { useLive, type QaEvent } from '../store/db';
import { isWork } from '../store/unsaved';
import { Icon } from '../ui/icons';
import { WITH_ACCOUNT } from './config';
import { useAccountRecord } from './record';
import { syncState } from './store';

const CLOSED_KEY = 'qa-compte-invitation';
const link = 'font-semibold underline underline-offset-2';

function closedForGood(): boolean {
  try {
    return localStorage.getItem(CLOSED_KEY) === 'fermee';
  } catch {
    return false;
  }
}

interface HintProps { events: readonly QaEvent[] }

export const AccountHint = (props: HintProps) => (WITH_ACCOUNT ? <Hint {...props} /> : null);

/** Under the first question of the app: the student may only be on a new device, and the answer be on its way. */
export const AlreadyHere = () => (WITH_ACCOUNT ? <Already /> : null);

function Hint({ events }: HintProps) {
  const record = useAccountRecord();
  const [closed, setClosed] = useState(closedForGood);
  if (record?.status === 'ok') return null;
  if (record !== null) {
    return (
      <p className="qa-notice-neutral mt-4" role="note" data-account={record.status}><Icon name="alert" size={18} />
        <span>
          {record.status === 'expired'
            ? 'Ta progression n\'est plus enregistrée en ligne\u202f: il faut te reconnecter. Rien n\'est perdu. '
            : 'Une question sur ton compte attend ta réponse. '}
          <Link href="/moi" className={link}>{record.status === 'expired' ? 'Me reconnecter' : 'Répondre'}</Link>
        </span>
      </p>
    );
  }
  if (closed || !events.some(isWork)) return null;
  const close = () => {
    setClosed(true);
    try { localStorage.setItem(CLOSED_KEY, 'fermee'); } catch { /* storage blocked: closed for this page */ }
  };
  return (
    <div className="qa-notice-neutral mt-4" style={{ alignItems: 'center', paddingBlock: 4 }} role="note" data-account="aucun">
      <span className="flex-1 min-w-0 py-2">
        Ta progression n'est que sur cet appareil. <Link href="/moi" className={link}>L'enregistrer en ligne</Link>
      </span>
      <button type="button" className="qa-icon-btn flex-none" style={{ width: 44, height: 44, marginRight: -8 }} aria-label="Ne plus afficher ce message" onClick={close}>
        <Icon name="close" size={18} />
      </button>
    </div>
  );
}

function Already() {
  const record = useAccountRecord();
  const id = record?.status === 'ok' ? record.id : null;
  const state = useLive(async () => (id === null ? null : syncState(id)), [id]);
  if (record !== null && record.status !== 'ok') return <Hint events={[]} />;
  if (record !== null && !state) return <p className="qa-hint mt-6">{'\u00a0'}</p>;
  return (
    <p className="qa-hint mt-6">
      {record === null ? 'Tu as déjà un compte\u202f? '
        : state!.checked_at !== null ? 'Ton compte n\'a pas encore d\'objectif\u202f: choisis-le ici pour commencer. '
          : state!.trouble === null ? 'Ta progression arrive de ton compte. ' : 'Ta progression n\'a pas encore pu arriver de ton compte. '}
      <Link href="/moi" className={link}>{record === null ? 'Retrouver ma progression' : 'Voir mon compte'}</Link>
    </p>
  );
}
