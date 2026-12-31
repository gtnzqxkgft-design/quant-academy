// The subjects, one tile each: at the top of the library, and on « Aujourd'hui ».

import { Fragment } from 'react';
import { Link } from 'wouter';
import type { Manifest } from '../../content/types';
import type { LangueInfo } from '../../content/langues';
import { plural } from '../../ui/format';
import '../../ui/library.css';
import { Couverture, type Matiere } from '../../ui/Couverture';
import { Dessin } from '../../ui/Dessin';
import { imageDe } from '../../ui/matieres';
import { inkOf } from './Cover';
import { shelves } from './library';

/** A short name for a tile: the whole one is the title of the page it opens. */
const SHORT: Record<string, string> = {
  maths: 'Maths et probabilités', physique: 'Physique et espace', info: 'Informatique', ia: 'Intelligence artificielle', logistique: 'Logistique et supply chain', finance: 'Finance', culture: 'Culture générale', pro: 'Métier et entretiens',
};

const TIGHT: Record<string, string> = { maths: 'Maths', info: 'Info', ia: 'IA', logistique: 'Logistique', culture: 'Culture' };
const ORDER = ['maths', 'finance', 'physique', 'ia', 'culture', 'logistique', 'info', 'pro'];
const place = (id: string): number => { const k = ORDER.indexOf(id); return k < 0 ? ORDER.length : k; };

/** The workshop is not a subject, but it is reached from here: a phone has no tab for it. */
const STUDIO = { ['--qa-cover' as string]: 'var(--qa-marine)' };

function Art({ matiere }: { matiere: Matiere }) {
  const image = imageDe(matiere);
  return <span className="qa-tile-art">{image ? <Dessin src={image} tot /> : <Couverture matiere={matiere} />}</span>;
}

/** `serre`: the name alone, three by three (Aujourd'hui). */
export function Tiles({ manifest, langue, serre = false }: { manifest: Manifest; langue: LangueInfo | null | undefined; serre?: boolean }) {
  const subjects = shelves(manifest).sort((a, b) => place(a.id) - place(b.id));
  return (
    <ul className="qa-tiles" data-serre={serre || undefined}>
      {subjects.map(({ id, label, modules }) => (
        <Fragment key={id}>
        <li data-id={id}>
          <Link href={`/cours/matiere/${id}`} className="qa-tile" style={inkOf(id)} data-domain={id}>
            <Art matiere={id} />
            <span className="qa-tile-name">{(serre ? TIGHT[id] : undefined) ?? SHORT[id] ?? label}</span>
            {!serre && <span className="qa-tile-meta">{modules.length > 0 ? plural(modules.length, 'module prêt', 'modules prêts') : 'En préparation'}</span>}
          </Link>
        </li>
        {id === 'info' && (
          <li data-id="studio">
            <Link href="/studio" className="qa-tile" style={STUDIO} data-domain="studio">
              <Art matiere="studio" />
              <span className="qa-tile-name">Studio</span>
              {!serre && <span className="qa-tile-meta">Programmes à modifier</span>}
            </Link>
          </li>
        )}
        </Fragment>
      ))}
      {langue && (
        <li data-id="langues">
          <Link href="/langues" className="qa-tile" style={inkOf('langues')} data-domain="langues">
            <Art matiere="langues" />
            <span className="qa-tile-name">Langues</span>
            {!serre && <span className="qa-tile-meta">{langue.titre}, {plural(langue.semaines.length, 'semaine')}</span>}
          </Link>
        </li>
      )}
    </ul>
  );
}
