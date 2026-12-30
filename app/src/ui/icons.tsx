// Line icons drawn for the app (24 × 24 grid, 1.75 stroke, round joins). Decorative: aria-hidden,
// every icon sits next to a word.

import type { ReactNode } from 'react';

export type IconName =
  | 'today' | 'sky' | 'review' | 'me' | 'close' | 'book' | 'check' | 'cross' | 'arrow-right' | 'arrow-left'
  | 'chevron-right' | 'compass' | 'text' | 'bookmark' | 'diamond' | 'steps' | 'pin' | 'trend' | 'alert'
  | 'pencil' | 'proof' | 'help' | 'code' | 'rewind' | 'flag' | 'eye' | 'layers' | 'columns' | 'bolt' | 'link'
  | 'play' | 'flag-check' | 'sun' | 'moon' | 'monitor' | 'list' | 'cards' | 'sparkle' | 'dot' | 'expand'
  | 'library' | 'search' | 'sliders' | 'grip' | 'chevron-up' | 'chevron-down' | 'chevron-left' | 'table' | 'download' | 'share' | 'copy' | 'checklist';

const PATHS: Record<IconName, ReactNode> = {
  today: <><rect x="3.5" y="5" width="17" height="15.5" rx="2.5" /><path d="M3.5 9.5h17M8 3v4M16 3v4" /><path d="M8 14h3" /></>,
  sky: <><path d="M12 3.5l1.9 5.6 5.6 1.9-5.6 1.9L12 18.5l-1.9-5.6L4.5 11l5.6-1.9z" /><path d="M19 17.5l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6z" /></>,
  review: <><path d="M20 11.5A8 8 0 0 0 6.3 6.3L4 8.5" /><path d="M4 4v4.5h4.5" /><path d="M4 12.5a8 8 0 0 0 13.7 5.2L20 15.5" /><path d="M20 20v-4.5h-4.5" /></>,
  me: <><circle cx="12" cy="8.5" r="3.8" /><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0" /></>,
  library: <><rect x="4" y="4" width="4.5" height="16" rx="1" /><rect x="8.5" y="6.5" width="4.5" height="13.5" rx="1" /><path d="M15 7.6l3.2-.9a.8.8 0 0 1 1 .6l2 11a.8.8 0 0 1-.6 1l-2.6.6a.8.8 0 0 1-1-.6L14.4 8.6a.8.8 0 0 1 .6-1z" /></>,
  search: <><circle cx="10.5" cy="10.5" r="6" /><path d="M15 15l5 5" /></>,
  close: <path d="M6 6l12 12M18 6L6 18" />,
  book: <><path d="M12 6.5C10.3 5 7.9 4.5 4 4.5v14c3.9 0 6.3.5 8 2 1.7-1.5 4.1-2 8-2v-14c-3.9 0-6.3.5-8 2z" /><path d="M12 6.5v14" /></>,
  check: <path d="M5 12.5l4.5 4.5L19 7.5" />,
  cross: <path d="M7 7l10 10M17 7L7 17" />,
  'arrow-right': <path d="M5 12h14M13 6l6 6-6 6" />,
  'arrow-left': <path d="M19 12H5M11 6l-6 6 6 6" />,
  'chevron-right': <path d="M9.5 6l6 6-6 6" />,
  'chevron-left': <path d="M14.5 6l-6 6 6 6" />,
  'chevron-up': <path d="M6 14.5l6-6 6 6" />,
  'chevron-down': <path d="M6 9.5l6 6 6-6" />,
  grip: <path d="M9 7h.1M15 7h.1M9 12h.1M15 12h.1M9 17h.1M15 17h.1" strokeWidth={2.6} />,
  compass: <><circle cx="12" cy="12" r="8.5" /><path d="M15.5 8.5l-2 5-5 2 2-5z" /></>,
  text: <path d="M4.5 6.5h15M4.5 11.5h15M4.5 16.5h9" />,
  bookmark: <path d="M6.5 3.5h11v17l-5.5-4-5.5 4z" />,
  diamond: <><path d="M12 3l8.5 9L12 21l-8.5-9z" /><path d="M3.5 12h17" /></>,
  steps: <><path d="M10 6.5h10M10 12h10M10 17.5h10" /><path d="M4.5 5.5l1.5-1v4" /><path d="M4 14h2.5l-2.5 3.5h2.5" /></>,
  pin: <><path d="M9 3.5h6l-1 5.5 3.5 3.5H6.5L10 9z" /><path d="M12 12.5V21" /></>,
  trend: <><path d="M3.5 17l5.5-5.5 4 4 7.5-7.5" /><path d="M14.5 8h6v6" /></>,
  alert: <><path d="M10.4 4.2L2.9 17.5a1.8 1.8 0 0 0 1.6 2.7h15a1.8 1.8 0 0 0 1.6-2.7L13.6 4.2a1.8 1.8 0 0 0-3.2 0z" /><path d="M12 9.5v4.5M12 17v.2" /></>,
  pencil: <><path d="M4 20l1-4.5L15.5 5a2.1 2.1 0 0 1 3 3L8 18.5z" /><path d="M13.5 7l3 3" /></>,
  proof: <><rect x="4" y="4" width="16" height="16" rx="2.5" /><path d="M8 12.5l2.5 2.5L16 9.5" /></>,
  help: <><circle cx="12" cy="12" r="8.5" /><path d="M9.6 9.3a2.5 2.5 0 1 1 3.4 2.4c-.6.3-1 .8-1 1.5v.6" /><path d="M12 16.6v.2" /></>,
  code: <path d="M8.5 7l-5 5 5 5M15.5 7l5 5-5 5" />,
  rewind: <><path d="M4 12a8 8 0 1 0 2.4-5.7L4 8.5" /><path d="M4 4v4.5h4.5" /><path d="M12 8v4l2.5 2" /></>,
  flag: <><path d="M5.5 21V4" /><path d="M5.5 4.5h11l-2 4 2 4h-11" /></>,
  expand: <><path d="M14.5 4h5.5v5.5" /><path d="M20 4l-6.5 6.5" /><path d="M9.5 20H4v-5.5" /><path d="M4 20l6.5-6.5" /></>,
  eye: <><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z" /><circle cx="12" cy="12" r="2.8" /></>,
  layers: <><path d="M12 3.5l9 4.5-9 4.5-9-4.5z" /><path d="M3 12.5l9 4.5 9-4.5" /></>,
  columns: <><rect x="3.5" y="4" width="7" height="16" rx="1.8" /><rect x="13.5" y="4" width="7" height="10" rx="1.8" /></>,
  bolt: <path d="M13 2.5L4.5 13.5h6.5l-1 8 8.5-11H12z" />,
  link: <><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1" /><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" /></>,
  play: <path d="M8 5.5v13l10.5-6.5z" />,
  'flag-check': <><circle cx="12" cy="12" r="8.5" /><path d="M8.3 12.3l2.6 2.6 5-5.4" /></>,
  sun: <><circle cx="12" cy="12" r="3.8" /><path d="M12 2.8v2.2M12 19v2.2M4.2 4.2l1.6 1.6M18.2 18.2l1.6 1.6M2.8 12H5M19 12h2.2M4.2 19.8l1.6-1.6M18.2 5.8l1.6-1.6" /></>,
  moon: <path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z" />,
  monitor: <><rect x="3" y="4.5" width="18" height="12" rx="2" /><path d="M8.5 20h7M12 16.5V20" /></>,
  list: <path d="M9 6.5h11M9 12h11M9 17.5h11M4.5 6.5h.1M4.5 12h.1M4.5 17.5h.1" />,
  cards: <><rect x="6.5" y="3.5" width="13" height="15" rx="2.5" /><path d="M4.5 7v11a2.5 2.5 0 0 0 2.5 2.5h9" /></>,
  sparkle: <path d="M12 3.5l1.9 5.6 5.6 1.9-5.6 1.9L12 18.5l-1.9-5.6L4.5 11l5.6-1.9z" />,
  dot: <circle cx="12" cy="12" r="2.5" />,
  table: <><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" /><path d="M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10" /></>,
  download: <><path d="M12 4v11M7.5 11l4.5 4.5 4.5-4.5" /><path d="M4.5 19.5h15" /></>,
  copy: <><rect x="8.5" y="8.5" width="11" height="11" rx="2.5" /><path d="M15.5 5.5v-.5a1.5 1.5 0 0 0-1.5-1.5H6A2.5 2.5 0 0 0 3.5 6v8A1.5 1.5 0 0 0 5 15.5h.5" /></>,
  share: <><path d="M12 15.5V4M8 7.5L12 3.5l4 4" /><path d="M7 11H5.5v9h13v-9H17" /></>,
  checklist: <><path d="M4 6.5l1.5 1.5L8.5 5M4 13l1.5 1.5L8.5 11.5" /><path d="M12 7h8M12 13.5h8M12 19.5h8" /><path d="M5.5 19.5h.1" /></>,
  sliders: <><path d="M4 8h4.2M13.8 8H20M4 16h8.2M17.8 16H20" /><circle cx="11" cy="8" r="2.8" /><circle cx="15" cy="16" r="2.8" /></>,
};

export function Icon({ name, size = 20, className, strokeWidth = 1.75 }:
  { name: IconName; size?: number; className?: string; strokeWidth?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={strokeWidth}
      strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" focusable="false" className={className}>
      {PATHS[name]}
    </svg>
  );
}

/** The icon of a card label (the type of a card is read by icon + word, never by colour alone). */
export function labelIcon(label: string, kind: string): IconName {
  const byLabel: Record<string, IconName> = {
    'DANS CE CHAPITRE': 'compass',
    EXPLICATION: 'text',
    'DÉFINITION': 'bookmark',
    'PROPRIÉTÉ': 'diamond',
    'MÉTHODE': 'steps',
    'À RETENIR': 'pin',
    FINANCE: 'trend',
    'PIÈGE': 'alert',
    EXEMPLE: 'pencil',
    'DÉMONSTRATION': 'proof',
    QUESTION: 'help',
    PYTHON: 'code',
    'RÉCAP': 'rewind',
    MISSION: 'flag',
    'PRÉDICTION': 'eye',
    'SÉRIE': 'layers',
    CLASSER: 'columns',
    'MÉMO': 'bolt',
    PONT: 'link',
    MANIPULE: 'sliders',
    FICHIER: 'table',
    'TRAVAIL PERSONNEL': 'checklist',
  };
  const byKind: Record<string, IconName> = {
    intro: 'compass', explication: 'text', question: 'help', predire: 'eye', piege: 'alert', exemple: 'pencil',
    estompe: 'pencil', demonstration: 'proof', serie: 'layers', classer: 'columns', memo: 'bolt', pont: 'link',
    python: 'code', recap: 'rewind', mission: 'flag', manipuler: 'sliders', fichier: 'table', travail: 'checklist',
  };
  return byLabel[label] ?? byKind[kind] ?? 'dot';
}
