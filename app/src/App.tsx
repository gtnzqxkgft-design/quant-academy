// Routes (hash, docs/quant_academy/V2.md §6): #/ Aujourd'hui, #/lecon/:chapitre (cards),
// #/lecon/:chapitre/texte (reading), #/pratique/:chapitre, #/quiz/:chapitre, #/test/:module, #/carte, #/revision, #/cloture,
// #/cours (the library), #/cours/matiere/:domaine, #/cours/:module, #/travaux and #/travaux/:carte (work done outside the app), #/moi. Languages (docs/quant_academy/LANGUES.md):
// #/langues (every language), #/langues/:code (its page: the course, or what it will be), #/langues/:code/:jour (a day), #/langues/zh/:jour, #/langues/zh/oreille, #/langues/zh/mots.

import type { Domain } from './content/types';
import { lazy, Suspense, type ReactNode } from 'react';
import { Route, Router, Switch, useLocation } from 'wouter';
import { useHashLocation } from 'wouter/use-hash-location';
import { Broken } from './ui/Broken';
import { passage } from './ui/passage';
import { Shell } from './ui/Shell';
import { Today } from './screens/Today';
import { NotFound } from './screens/Soon';
import { Me } from './screens/Me';
import { ModulePage } from './screens/library/page';

const Lesson = lazy(() => import('./screens/Lesson').then((m) => ({ default: m.Lesson })));
const Reading = lazy(() => import('./screens/Reading').then((m) => ({ default: m.Reading })));
const Review = lazy(() => import('./screens/work/Review').then((m) => ({ default: m.Review })));
const Notebook = lazy(() => import('./screens/notebook/Notebook').then((m) => ({ default: m.Notebook })));
const NotebookLine = lazy(() => import('./screens/notebook/Notebook').then((m) => ({ default: m.NotebookLine })));
const Practice = lazy(() => import('./screens/work/Practice').then((m) => ({ default: m.Practice })));
const Quiz = lazy(() => import('./screens/work/Quiz').then((m) => ({ default: m.Quiz })));
const ModuleTest = lazy(() => import('./screens/work/ModuleTest').then((m) => ({ default: m.ModuleTest })));
const Cloture = lazy(() => import('./screens/work/Cloture').then((m) => ({ default: m.Cloture })));
const Works = lazy(() => import('./screens/Works').then((m) => ({ default: m.Works })));
const WorkAlone = lazy(() => import('./screens/Works').then((m) => ({ default: m.WorkAlone })));
const Langues = lazy(() => import('./screens/langues/Langues').then((m) => ({ default: m.Langues })));
const ChoixLangue = lazy(() => import('./screens/langues/Choix').then((m) => ({ default: m.ChoixLangue })));
const FicheLangue = lazy(() => import('./screens/langues/Choix').then((m) => ({ default: m.FicheLangue })));
const Seance = lazy(() => import('./screens/langues/Seance').then((m) => ({ default: m.Seance })));
const Oreille = lazy(() => import('./screens/langues/Oreille').then((m) => ({ default: m.Oreille })));
const MesMots = lazy(() => import('./screens/langues/MesMots').then((m) => ({ default: m.MesMots })));
const Library = lazy(() => import('./screens/library/Library').then((m) => ({ default: m.Library })));
const Parcours = lazy(async () => ({ default: (await import('./screens/library/Parcours')).Parcours }));
const PathPage = lazy(() => import('./screens/library/PathPage').then((m) => ({ default: m.PathPage })));
const RayonPage = lazy(() => import('./screens/library/Salles').then((m) => ({ default: m.RayonPage })));
const Shelf = lazy(() => import('./screens/library/Library').then((m) => ({ default: m.Shelf })));
const Studio = lazy(() => import('./screens/studio/Studio').then((m) => ({ default: m.Studio })));
const Sky = lazy(() => import('./screens/Sky').then((m) => ({ default: m.Sky })));

/** A screen that breaks says so, and the others still open. */
function Screens({ children }: { children: ReactNode }) {
  const [path] = useLocation();
  return <Broken path={path}>{children}</Broken>;
}

function Pending() {
  return <div className="qa-stage pt-20" aria-busy="true"><div className="qa-skeleton h-72" /></div>;
}

export function App() {
  return (
    <Router hook={useHashLocation} aroundNav={passage}>
      <Screens><Switch>
        <Route path="/lecon/:chapitre/texte">
          {(params) => (
            <Shell focus><Suspense fallback={<Pending />}><Reading id={decodeURIComponent(params.chapitre)} /></Suspense></Shell>
          )}
        </Route>
        <Route path="/lecon/:chapitre">
          {(params) => (
            <Shell focus><Suspense fallback={<Pending />}><Lesson id={decodeURIComponent(params.chapitre)} /></Suspense></Shell>
          )}
        </Route>
        <Route path="/pratique/:chapitre">
          {(params) => <Shell><Suspense fallback={<Pending />}><Practice key={params.chapitre} id={decodeURIComponent(params.chapitre)} /></Suspense></Shell>}
        </Route>
        <Route path="/pratique/:chapitre/:choix">
          {(params) => <Shell><Suspense fallback={<Pending />}><Practice key={params.chapitre} id={decodeURIComponent(params.chapitre)} choix={decodeURIComponent(params.choix)} /></Suspense></Shell>}
        </Route>
        <Route path="/quiz/:chapitre">
          {(params) => <Shell><Suspense fallback={<Pending />}><Quiz key={params.chapitre} id={decodeURIComponent(params.chapitre)} /></Suspense></Shell>}
        </Route>
        <Route path="/test/:module">
          {(params) => <Shell><Suspense fallback={<Pending />}><ModuleTest key={params.module} id={decodeURIComponent(params.module)} /></Suspense></Shell>}
        </Route>
        <Route path="/cours/matiere/:domaine">
          {(params) => <Shell><Suspense fallback={<Pending />}><Shelf key={params.domaine} id={decodeURIComponent(params.domaine)} /></Suspense></Shell>}
        </Route>
        <Route path="/cours/matiere/:domaine/:rayon">
          {(params) => <Shell><Suspense fallback={<Pending />}><RayonPage domaine={decodeURIComponent(params.domaine) as Domain} id={decodeURIComponent(params.rayon)} /></Suspense></Shell>}
        </Route>
        <Route path="/cours/parcours"><Shell><Suspense fallback={<Pending />}><Parcours /></Suspense></Shell></Route>
        <Route path="/cours/parcours/:id">
          {(params) => <Shell><Suspense fallback={<Pending />}><PathPage key={params.id} id={decodeURIComponent(params.id)} /></Suspense></Shell>}
        </Route>
        <Route path="/cours/:module">
          {(params) => <Shell><Suspense fallback={<Pending />}><ModulePage key={params.module} id={decodeURIComponent(params.module)} /></Suspense></Shell>}
        </Route>
        <Route path="/cours"><Shell><Suspense fallback={<Pending />}><Library /></Suspense></Shell></Route>
        <Route path="/carte"><Shell><Suspense fallback={<Pending />}><Sky /></Suspense></Shell></Route>
        <Route path="/revision"><Shell><Suspense fallback={<Pending />}><Review /></Suspense></Shell></Route>
        <Route path="/carnet/:notion">
          {(params) => <Shell><Suspense fallback={<Pending />}><NotebookLine key={params.notion} id={decodeURIComponent(params.notion)} /></Suspense></Shell>}
        </Route>
        <Route path="/carnet"><Shell><Suspense fallback={<Pending />}><Notebook /></Suspense></Shell></Route>
        <Route path="/cloture"><Shell><Suspense fallback={<Pending />}><Cloture /></Suspense></Shell></Route>
        <Route path="/travaux/:carte">
          {(params) => (
            <Shell focus><Suspense fallback={<Pending />}><WorkAlone key={params.carte} id={decodeURIComponent(params.carte)} /></Suspense></Shell>
          )}
        </Route>
        <Route path="/travaux"><Shell><Suspense fallback={<Pending />}><Works /></Suspense></Shell></Route>
        <Route path="/langues/zh/oreille"><Shell><Suspense fallback={<Pending />}><Oreille /></Suspense></Shell></Route>
        <Route path="/langues/zh/mots"><Shell><Suspense fallback={<Pending />}><MesMots /></Suspense></Shell></Route>
        <Route path="/langues/zh/:jour">
          {(params) => <Shell focus><Suspense fallback={<Pending />}><Seance key={params.jour} jour={decodeURIComponent(params.jour)} /></Suspense></Shell>}
        </Route>
        <Route path="/langues/zh"><Shell><Suspense fallback={<Pending />}><Langues /></Suspense></Shell></Route>
        <Route path="/langues/:code/:jour">
          {(params) => <Shell focus><Suspense fallback={<Pending />}><Seance key={`${params.code}.${params.jour}`} jour={decodeURIComponent(params.jour)} /></Suspense></Shell>}
        </Route>
        <Route path="/langues/:code">
          {(params) => <Shell><Suspense fallback={<Pending />}><FicheLangue key={params.code} code={params.code} /></Suspense></Shell>}
        </Route>
        <Route path="/langues"><Shell><Suspense fallback={<Pending />}><ChoixLangue /></Suspense></Shell></Route>
        <Route path="/studio/:experience">
          {(params) => <Shell><Suspense fallback={<Pending />}><Studio experience={params.experience} /></Suspense></Shell>}
        </Route>
        <Route path="/studio"><Shell><Suspense fallback={<Pending />}><Studio /></Suspense></Shell></Route>
        <Route path="/moi"><Shell><Me /></Shell></Route>
        <Route path="/"><Shell><Today /></Shell></Route>
        <Route><Shell><NotFound /></Shell></Route>
      </Switch></Screens>
    </Router>
  );
}
