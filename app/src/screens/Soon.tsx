// Tabs that arrive with lot B (sky map, reviews, settings): a short, factual placeholder.

import { useEffect, useState } from 'react';
import { Link } from 'wouter';
import { Icon, type IconName } from '../ui/icons';
import { setTheme, storedTheme, type ThemeChoice } from '../ui/theme';

function Placeholder({ icon, title, text, children, sky = false }:
  { icon: IconName; title: string; text: string; children?: React.ReactNode; sky?: boolean }) {
  return (
    <div className="qa-page">
      <h1 className="qa-h1 mt-2 md:mt-0">{title}</h1>
      <section className={(sky ? 'qa-sky ' : 'qa-card ') + 'mt-6 p-6 md:p-8 qa-rise'}>
        {sky && <Stars />}
        <div className="relative">
          <span className={'grid h-12 w-12 place-items-center rounded-2xl ' + (sky ? 'bg-white/10' : 'bg-surface-2')}>
            <Icon name={icon} size={24} />
          </span>
          <p className="mt-5 text-[17px] leading-relaxed" style={{ maxWidth: '34em' }}>{text}</p>
          <p className={'mt-3 text-sm ' + (sky ? 'text-white/70' : 'text-ink-2')}>Bientôt disponible.</p>
        </div>
      </section>
      {children}
    </div>
  );
}

/** Unlit stars in fixed places: no star is lit until a skill is verified. */
function Stars() {
  const stars = Array.from({ length: 46 }, (_, k) => {
    const x = (k * 73.13) % 100;
    const y = (k * 37.77 + (k % 7) * 11) % 100;
    const r = 0.6 + ((k * 13) % 5) * 0.18;
    return { x, y, r, o: 0.18 + ((k * 29) % 7) * 0.05 };
  });
  return (
    <svg className="pointer-events-none absolute inset-0 h-full w-full" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
      {stars.map((s, k) => <circle key={k} cx={s.x} cy={s.y} r={s.r * 0.35} fill="#E8E8EC" opacity={s.o} />)}
    </svg>
  );
}

export function SkySoon() {
  return (
    <Placeholder sky icon="sky" title="Carte du ciel"
      text="Tout le cursus sur une seule carte : mathématiques, physique et espace, informatique, intelligence artificielle, finance. Une étoile s'allume seulement quand une notion est vérifiée, jamais pour une simple visite." />
  );
}

export function ReviewSoon() {
  return (
    <Placeholder icon="review" title="Réviser"
      text="Les révisions espacées arrivent : chaque notion vue dans une leçon reviendra au bon moment, toutes matières mélangées, avec de nouvelles valeurs." />
  );
}

export function PracticeSoon({ id }: { id: string }) {
  return (
    <Placeholder icon="pencil" title="Pratique et quiz"
      text="Les exercices et le quiz de ce chapitre arrivent bientôt dans cette version.">
      <Link href={`/lecon/${id}`} className="qa-btn qa-btn-secondary mt-6"><Icon name="arrow-left" size={18} />Retour à la leçon</Link>
    </Placeholder>
  );
}

const THEMES: { id: ThemeChoice; label: string; icon: IconName }[] = [
  { id: 'systeme', label: 'Système', icon: 'monitor' },
  { id: 'clair', label: 'Clair', icon: 'sun' },
  { id: 'sombre', label: 'Sombre', icon: 'moon' },
];

export function Me() {
  const [theme, setChoice] = useState<ThemeChoice>(storedTheme());
  useEffect(() => {
    const sync = () => setChoice(storedTheme());
    window.addEventListener('qa-theme', sync);
    return () => window.removeEventListener('qa-theme', sync);
  }, []);
  return (
    <div className="qa-page">
      <h1 className="qa-h1 mt-2 md:mt-0">Moi</h1>
      <section className="qa-card mt-6 qa-rise">
        <h2 className="qa-h2">Apparence</h2>
        <p className="qa-hint mt-1">Par défaut, l'app suit le réglage de ton appareil.</p>
        <div className="qa-seg-control mt-4" role="group" aria-label="Thème">
          {THEMES.map((t) => (
            <button key={t.id} type="button" aria-pressed={theme === t.id} onClick={() => { setTheme(t.id); setChoice(t.id); }}
              className="inline-flex items-center justify-center gap-2">
              <Icon name={t.icon} size={17} />{t.label}
            </button>
          ))}
        </div>
      </section>
      <section className="qa-card mt-4">
        <h2 className="qa-h2">Objectif et progression</h2>
        <p className="mt-2 text-[15px] text-ink-2 leading-relaxed">
          L'objectif d'heures par semaine, le temps passé et l'export de ta progression arrivent bientôt. Ta progression est déjà enregistrée sur cet appareil.
        </p>
      </section>
    </div>
  );
}

export function NotFound() {
  return (
    <div className="qa-page">
      <div className="qa-card mt-12 text-center">
        <p className="font-semibold">Cette page n'existe pas.</p>
        <Link href="/" className="qa-btn qa-btn-secondary mt-5">Aller à l'accueil</Link>
      </div>
    </div>
  );
}
