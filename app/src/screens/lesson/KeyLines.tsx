// « Réponse attendue » : the key of each part of a question, under a solution or in a correction.

import type { KeyLine } from '../../engine/lesson/attempt';
import { MathText } from '../../ui/katex';
import { OrderSaid } from '../../ui/OrderList';

export function KeyLines({ keys, className = '' }: { keys: readonly KeyLine[]; className?: string }) {
  return keys.map((line, k) => {
    const label = <span className="qa-hint">{keys.length > 1 && line.label ? `Réponse attendue ${line.label}` : 'Réponse attendue'}{'\u202f'}:</span>;
    if (line.code !== undefined) return <div key={k} className={`qa-prose ${className}`}>{label}<pre className="qa-output mt-2" tabIndex={0}>{line.code}</pre></div>;
    if (line.items) return <div key={k} className={`qa-prose ${className}`}>{label}<OrderSaid items={line.items} /></div>;
    return (
      <p key={k} className={`qa-key-line qa-prose ${className}`}>
        {label}
        {line.html !== null ? <span dangerouslySetInnerHTML={{ __html: line.html }} /> : line.text !== undefined ? <span>{line.text}</span> : <MathText text={line.math ?? ''} />}
      </p>
    );
  });
}
