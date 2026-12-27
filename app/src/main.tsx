import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource-variable/inter';
import '@fontsource/space-grotesk/latin-500.css';
import '@fontsource/space-grotesk/latin-600.css';
import 'katex/dist/katex.min.css';
import './styles.css';
import { App } from './App';
import { isChapterId, loadChapter, loadManifest } from './content/loader';
import { watchMathBreaks } from './ui/mathBreaks';
import { requestPersistence } from './store/db';
import { initActivity } from './store/activity';
import { startAccount } from './account/start';
import { initTheme } from './ui/theme';
import { registerServiceWorker } from './ui/pwa';
import { UnsavedNotice } from './ui/Unsaved';

initTheme();
void requestPersistence();
initActivity();

// Start the downloads before React renders: the manifest, and the chapter of a lesson link.
void loadManifest().catch(() => undefined);
const opened = /^#\/lecon\/([^/?]+)/.exec(location.hash);
if (opened && isChapterId(decodeURIComponent(opened[1]!))) void loadChapter(decodeURIComponent(opened[1]!)).catch(() => undefined);

const root = document.getElementById('root')!;
watchMathBreaks(root);
createRoot(root).render(<StrictMode><UnsavedNotice /><App /></StrictMode>);
registerServiceWorker();
startAccount();
