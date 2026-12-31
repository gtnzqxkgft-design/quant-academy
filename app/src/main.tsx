import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource-variable/inter';
import './ui/polices.css';
import 'katex/dist/katex.min.css';
import './styles.css';
import './ui/base.css';
import './ui/ordi.css';
import './ui/lecon.css';
import './ui/dessins.css';
import { App } from './App';
import { isChapterId, loadChapter, loadManifest } from './content/loader';
import { watchMathBreaks } from './ui/mathBreaks';
import { requestPersistence } from './store/db';
import { initActivity } from './store/activity';
import { startAccount } from './account/start';
import { initTheme } from './ui/theme';
import { registerServiceWorker } from './ui/pwa';
import { UnsavedNotice } from './ui/Unsaved';
import { ZoneAnnonces } from './ui/annonce';
import { initDefilement } from './ui/defilement';
import { initEcran } from './ui/ecran';

initTheme();
initEcran();
initDefilement();
void requestPersistence();
initActivity();

// Start the downloads before React renders: the manifest, and the chapter of a lesson link.
void loadManifest().catch(() => undefined);
const opened = /^#\/lecon\/([^/?]+)/.exec(location.hash);
if (opened && isChapterId(decodeURIComponent(opened[1]!))) void loadChapter(decodeURIComponent(opened[1]!)).catch(() => undefined);

const root = document.getElementById('root')!;
watchMathBreaks(root);
createRoot(root).render(<StrictMode><UnsavedNotice /><App /><ZoneAnnonces /></StrictMode>);
registerServiceWorker();
startAccount();
