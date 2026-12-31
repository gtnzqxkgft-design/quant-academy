// The picture of each subject (ui/matieres/*.svg, drawn like the ones of the courses): files of the app, kept on the device
// with it. A subject without one has the computed cover of ui/Couverture.tsx.

import type { Matiere } from './Couverture';

const FILES = import.meta.glob<string>('./matieres/*.svg', { eager: true, query: '?url&no-inline', import: 'default' });

export const imageDe = (matiere: Matiere): string | null => FILES[`./matieres/${matiere}.svg`] ?? null;
