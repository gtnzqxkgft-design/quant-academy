// In the place of a screen that could not open: without it, the whole page goes blank. Most of the time a part of the app
// is no longer there, because another window has just updated it (src/ui/pwa.ts): opening the page again brings everything back.

import { Component, type ReactNode } from 'react';

interface State {
  broken: boolean;
  path: string;                                    // of the screen that broke
}

export class Broken extends Component<{ path: string; children: ReactNode }, State> {
  override state: State = { broken: false, path: this.props.path };

  static getDerivedStateFromError(): Partial<State> {
    return { broken: true };
  }

  /** Another screen is asked: this one may open. */
  static getDerivedStateFromProps(props: { path: string }, state: State): Partial<State> | null {
    return props.path === state.path ? null : { broken: false, path: props.path };
  }

  override render(): ReactNode {
    if (!this.state.broken) return this.props.children;
    return (
      <main className="qa-page">
        <div className="qa-card mt-12 text-center" role="alert" data-screen="casse">
          <p className="font-semibold">Cet écran ne s'est pas ouvert.</p>
          <p className="mt-2">Recharge l'app pour continuer.</p>
          <button type="button" className="qa-btn qa-btn-primary mt-5" onClick={() => location.reload()}>Recharger l'app</button>
          {this.state.path !== '/' && <p className="mt-2"><a href="#/" className="qa-btn qa-btn-quiet">Aller à l'accueil</a></p>}
        </div>
      </main>
    );
  }
}
