// The engine that reads the documents of the student: the Python of moteur/, run on this device by the Python of the app (src/python).
// The file never leaves the device: its bytes go to the worker, the text of its pages comes back and is kept in IndexedDB.
//
// The worker may have been replaced since the last question (python.ts), so nothing is taken for granted: when it says that the
// engine or the document is not there, they are given again, and the question is asked a second time.

import pypdfUrl from '../../python/pypdf.zip?url';
import exempleUrl from '../../../moteur/exemples/hedge-funds.pdf?url';
import { moteur, PythonError, type GesteMoteur } from '../python/python';
import { dropKv, getKv, setKv } from '../store/db';

const SOURCES = import.meta.glob<string>('../../../moteur/*.py', { query: '?raw', import: 'default', eager: true });
/** What the browser runs: evaluer.py measures, on the machine of the author. */
const FICHIERS = Object.fromEntries(Object.entries(SOURCES).map(([path, text]) => [path.split('/').pop()!, text]).filter(([name]) => name !== 'evaluer.py'));
const GARDE = 'qa-moteur';
const CLE = 'moteur:document';
export const OCTETS_MAX = 30 * 1024 * 1024;

export interface DocumentLu { cle: string; nom: string; pages: string[][]; exemple: boolean }
export interface Ouvert { pages: number; passages: number; mots: number }
export interface Citation { page: number; titre: string; extrait: string; phrases: string[] }
export interface Consulte { page: number; titre: string; texte: string; part: number; score: number }
export interface Reponse { vide: boolean; seuil: number; absents: string[]; citations: Citation[]; consultes: Consulte[] }
export type Raison = 'abime' | 'protege' | 'scan' | 'lourd' | 'reseau' | 'python';

export class Refuse extends Error {
  constructor(readonly raison: Raison) { super(raison); }
}

/** A file of the app, kept on the device from the first time: the engine works without a network afterwards. */
async function fichier(url: string): Promise<ArrayBuffer> {
  const kept = 'caches' in globalThis ? await caches.open(GARDE).catch(() => null) : null;
  const here = await kept?.match(url);
  if (here) return here.arrayBuffer();
  const response = await fetch(url).catch(() => null);
  if (!response?.ok) throw new Refuse('reseau');
  await kept?.put(url, response.clone()).catch(() => undefined);
  return response.arrayBuffer();
}

type Dit<T> = T & { absent?: 'moteur' | 'document'; illisible?: Raison };

async function demande<T>(geste: () => GesteMoteur, suit?: (faites: number, total: number) => void, lu?: DocumentLu): Promise<T> {
  for (let essai = 0; essai < 4; essai += 1) {
    const dit = await moteur<Dit<T>>(geste(), suit).catch((error: unknown) => {
      throw error instanceof PythonError ? new Refuse('python') : error;
    });
    if (dit === null) throw new Refuse('python');
    if (dit.illisible) throw new Refuse(dit.illisible);
    if (dit.absent === undefined) return dit;
    if (dit.absent === 'moteur') await moteur({ nom: 'monter', fichiers: FICHIERS, pypdf: await fichier(pypdfUrl) });
    else if (lu) await ouvrir(lu);
  }
  throw new Refuse('python');
}

/** Reads a PDF, page by page, and keeps its text on this device. */
export async function lire(nom: string, octets: ArrayBuffer, exemple: boolean, suit: (faites: number, total: number) => void): Promise<DocumentLu> {
  if (octets.byteLength > OCTETS_MAX) throw new Refuse('lourd');
  const { pages } = await demande<{ pages: string[][] }>(() => ({ nom: 'lire', octets }), suit);
  const lu: DocumentLu = { cle: crypto.randomUUID?.() ?? String(Math.random()), nom, pages, exemple };
  await setKv(CLE, lu).catch(() => undefined);
  return lu;
}

export const lireExemple = async (suit: (faites: number, total: number) => void): Promise<DocumentLu> => lire('Panorama des hedge funds', await fichier(exempleUrl), true, suit);
export const documentGarde = (): Promise<DocumentLu | undefined> => getKv<DocumentLu>(CLE).catch(() => undefined);
export const oublier = (): Promise<void> => dropKv(CLE);
export const ouvrir = (lu: DocumentLu): Promise<Ouvert> => demande<Ouvert>(() => ({ nom: 'ouvrir', cle: lu.cle, pages: lu.pages }));
export const poser = (lu: DocumentLu, question: string): Promise<Reponse> => demande<Reponse>(() => ({ nom: 'poser', cle: lu.cle, question }), undefined, lu);
