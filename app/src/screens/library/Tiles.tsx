// The subjects, one tile each: at the top of the library, and on « Aujourd'hui ».

import { Link } from 'wouter';
import type { Manifest } from '../../content/types';
import type { LangueInfo } from '../../content/langues';
import { plural } from '../../ui/format';
import '../../ui/library.css';
import { Drawing, inkOf } from './Cover';
import { shelves } from './library';

/** A short name for a tile: the whole one is the title of the page it opens. */
const SHORT: Record<string, string> = {
  maths: 'Maths et probabilités', physique: 'Physique et espace', info: 'Informatique et IA', finance: 'Finance', pro: 'Métier et entretiens',
};

export function Tiles({ manifest, langue }: { manifest: Manifest; langue: LangueInfo | null | undefined }) {
  return (
    <ul className="qa-tiles">
      {shelves(manifest).map(({ id, label, modules }) => (
        <li key={id}>
          <Link href={`/cours/matiere/${id}`} className="qa-tile" style={inkOf(id)} data-domain={id}>
            <Drawing names={[id]} className="qa-tile-art" />
            <span className="qa-tile-name">{SHORT[id] ?? label}</span>
            <span className="qa-tile-meta">{modules.length > 0 ? plural(modules.length, 'module prêt', 'modules prêts') : 'En préparation'}</span>
          </Link>
        </li>
      ))}
      {langue && (
        <li>
          <Link href="/langues" className="qa-tile" style={inkOf('langues')} data-domain="langues">
            <span className="qa-tile-art qa-tile-sign" lang="zh-Hans" aria-hidden="true">文</span>
            <span className="qa-tile-name">Langues</span>
            <span className="qa-tile-meta">{langue.titre}, {plural(langue.semaines.length, 'semaine')}</span>
          </Link>
        </li>
      )}
    </ul>
  );
}
