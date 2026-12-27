// The spreadsheet files of a lesson (docs/quant_academy/V2.md §3.3, academy/tools/sheets.py), as the student saves them: the
// very bytes that were published, under the readable name (ui/FileOffer.tsx). They are kept with the courses
// (src/offline/): a file never opened is on the device too. One that is not there yet comes from the network, and stays.

import { inTurn, looksRight, readSheet, typeOf } from '../offline/kept';
import { wholeFetch } from '../offline/net';
import { ContentError, keepOpened, SILENT_MS } from './loader';
import type { CardFile, ChapterContent } from './types';

/** Address of a file, relative to the page: only for `download`, which knows a page of the network from the file. */
const fileUrl = (file: CardFile): string => `content/${file.chemin}`;

async function download(file: CardFile): Promise<ArrayBuffer> {
  let response: Response;
  try {
    response = await wholeFetch(fileUrl(file), { cache: 'no-cache', redirect: 'manual' }, SILENT_MS);
  } catch {
    throw new ContentError('Ce fichier n\'est pas encore sur cet appareil. Reconnecte-toi, puis réessaie.', true);
  }
  if (response.status === 404 || response.status === 410) throw new ContentError('Ce fichier est introuvable. Recharge la page, puis réessaie.');
  if (response.status >= 500) throw new ContentError('Ce fichier n\'est pas encore sur cet appareil, et le site ne répond pas. Réessaie plus tard.', true);
  const bytes = await response.arrayBuffer();
  if (response.ok && bytes.byteLength === file.octets && looksRight(file.chemin, bytes)) return bytes;
  throw new ContentError('Le réseau a répondu autre chose que ce fichier, sans doute une page de connexion ou de blocage. Essaie avec un autre réseau, ou plus tard.', true);
}

async function read(file: CardFile): Promise<Blob> {
  const bytes = await inTurn(file.chemin, async () => {
    const kept = await readSheet(file.chemin, file.octets);
    if (kept !== null) return kept;
    const given = await download(file);
    await keepOpened(file.chemin, given);
    return given;
  });
  return new Blob([bytes], { type: typeOf(file.chemin) });
}

const opened = new Map<string, Promise<Blob>>();

/** The content of a file: from this device when it is there, else from the network, then kept. Read once per page. */
export function openFile(file: CardFile): Promise<Blob> {
  let pending = opened.get(file.chemin);
  if (pending === undefined) {
    pending = read(file);
    opened.set(file.chemin, pending);
    pending.catch(() => opened.delete(file.chemin));
  }
  return pending;
}

/** The files of the lesson on screen, asked for as soon as it is there: the download of every course may be busy for minutes with
 * the others, and the network may be gone before it comes to them. What fails is said by the card, when it is shown. */
export function openFiles(chapter: ChapterContent): void {
  for (const card of chapter.sections.flatMap((section) => section.cards)) {
    for (const file of [card.fichier, card.corrige]) if (file) openFile(file).catch(() => undefined);
  }
}

/** '12 Ko' (1 Ko = 1024 bytes, as the file managers count). */
export function sizeText(octets: number): string {
  return `${Math.max(1, Math.round(octets / 1024))}\u202fKo`;
}
