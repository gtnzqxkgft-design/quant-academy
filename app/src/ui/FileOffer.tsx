// A spreadsheet file to download: its name, its size, a real link that saves it under that name, and how to open it in
// each program. The link points at the bytes already read (content/files.ts): it works offline, on a phone and on a
// computer. Until they are read and known to be right, it leads nowhere: followed to the network, it could save the page of a
// hotel under the name of the file, or leave the app. On a touch screen that can share files, a second button hands the file to
// another app.

import { useEffect, useId, useState } from 'react';
import type { CardFile } from '../content/types';
import { openFile, sizeText } from '../content/files';
import { Icon } from './icons';
import './works.css';

const KIND: Record<CardFile['type'], string> = { csv: 'Données (CSV)', xlsx: 'Classeur (XLSX)' };
const REVOKE_AFTER_MS = 60_000;          // a download may still be reading the address when the card closes
const SLOW_MS = 300;                     // a file kept on the device is ready before: nothing flickers

/** How each program opens it. A student who has never opened a CSV reads one line, the one of his program. */
const HOW: Record<CardFile['type'], [string, string][]> = {
  csv: [
    ['Excel', 'double-clique sur le fichier. Si un bandeau jaune apparaît, clique sur « Activer la modification ».'],
    ['LibreOffice', 'dans la fenêtre d\'import, garde « Unicode (UTF-8) » et coche « Point-virgule » seul. Coche aussi « Détecter les nombres spéciaux » : sans cette case, les dates restent du texte.'],
    ['Google Sheets', 'dans une feuille vide, règle d\'abord Fichier, Paramètres sur « France » (sinon 12,5 devient du texte), puis Fichier, Importer. Si tout tombe dans une seule colonne, choisis un séparateur personnalisé et tape « ; ».'],
    ['Dans tous les cas', 'enregistre ta copie en .xlsx (dans Google Sheets, c\'est automatique) : un CSV perd les formules.'],
  ],
  xlsx: [
    ['Excel', 'double-clique sur le fichier. Si un bandeau jaune apparaît, clique sur « Activer la modification ».'],
    ['LibreOffice', 'double-clique, travaille, puis enregistre en gardant le format .xlsx.'],
    ['Google Sheets', 'dans une feuille vide, Fichier, Importer, puis « Remplacer la feuille de calcul ».'],
  ],
};

function useShare(file: CardFile, blob: Blob | null): (() => void) | null {
  if (blob === null || typeof navigator === 'undefined' || typeof navigator.canShare !== 'function') return null;
  if (!window.matchMedia?.('(pointer: coarse)').matches) return null;
  const shared = new File([blob], file.nom, { type: blob.type });
  if (!navigator.canShare({ files: [shared] })) return null;
  return () => { void navigator.share({ files: [shared] }).catch(() => undefined); };       // closed without choosing: nothing to say
}

export function FileOffer({ file, title, how = true }: { file: CardFile; title?: string; how?: boolean }) {
  const [blob, setBlob] = useState<Blob | null>(null);
  const [url, setUrl] = useState<string | null>(null);
  const [problem, setProblem] = useState<string | null>(null);
  const [asked, setAsked] = useState(0);
  const [attempt, setAttempt] = useState(0);
  const [slow, setSlow] = useState(false);
  const id = useId();

  useEffect(() => {
    let alive = true;
    let made: string | null = null;
    setProblem(null);
    setSlow(false);
    const timer = window.setTimeout(() => setSlow(true), SLOW_MS);
    openFile(file).then((content) => {
      if (!alive) return;
      made = URL.createObjectURL(content);
      setBlob(content);
      setUrl(made);
    }).catch((error: unknown) => { if (alive) setProblem(error instanceof Error ? error.message : 'Ce fichier ne répond pas.'); });
    return () => {
      alive = false;
      window.clearTimeout(timer);
      setUrl(null);
      setBlob(null);
      if (made !== null) window.setTimeout(() => URL.revokeObjectURL(made!), REVOKE_AFTER_MS);
    };
  }, [file, attempt]);

  const share = useShare(file, blob);
  return (
    <section className="qa-file" aria-labelledby={id} data-file={file.nom}>
      {title && <p className="qa-section-label mb-2">{title}</p>}
      <div className="qa-file-head">
        <span className="qa-file-icon"><Icon name="table" size={22} /></span>
        <span className="min-w-0">
          <span className="qa-file-name" id={id}>{file.nom}</span>
          <span className="qa-hint block">{KIND[file.type]} · {sizeText(file.octets)}</span>
        </span>
      </div>
      {problem === null ? (
        <div className="qa-file-actions">
          <a className="qa-btn qa-btn-secondary" role={url === null ? 'link' : undefined} aria-disabled={url === null ? true : undefined} href={url ?? undefined}
            download={file.nom} data-action="telecharger" onClick={() => { if (url !== null) setAsked((n) => n + 1); }}>
            <Icon name="download" size={18} />{url === null && slow ? 'Un instant…' : 'Télécharger'}
          </a>
          {share && <button type="button" className="qa-btn qa-btn-secondary" onClick={share} data-action="envoyer"><Icon name="share" size={18} />Envoyer vers</button>}
        </div>
      ) : (
        <>
          <p className="qa-notice mt-3" role="alert"><Icon name="alert" size={18} /><span className="flex-1">{problem}</span></p>
          <div className="qa-file-actions">
            <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setAttempt((n) => n + 1)} data-action="reessayer">Réessayer</button>
          </div>
        </>
      )}
      <p className="qa-hint qa-file-said" role="status">{asked > 0 && `Cherche « ${file.nom} » dans tes téléchargements.`}</p>
      {how && (
        <details className="qa-disclosure qa-file-how">
          <summary className="qa-hint"><Icon name="chevron-right" size={16} strokeWidth={2.25} className="qa-disclosure-mark" />Comment l'ouvrir</summary>
          <dl>{HOW[file.type].map(([program, words]) => <div key={program}><dt>{program}</dt><dd>{words}</dd></div>)}</dl>
        </details>
      )}
    </section>
  );
}
