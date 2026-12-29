import { describe, expect, it } from 'vitest';
import { withQuestion } from './demande';

describe('the question of a statement', () => {
  it('sets the last sentence apart when it asks', () => {
    expect(withQuestion('<p>Un fonds vaut 100. Combien vaut-il\u202f?</p>')).toBe('<p>Un fonds vaut 100.</p><p class="qa-demande">Combien vaut-il\u202f?</p>');
  });
  it('takes a last paragraph whole', () => {
    expect(withQuestion('<p>Un fait.</p>\n<p>Quelle valeur\u202f?</p>')).toBe('<p>Un fait.</p>\n<p class="qa-demande">Quelle valeur\u202f?</p>');
  });
  it('reads a statement written without its paragraph', () => {
    expect(withQuestion('Un fonds vaut 100. Combien vaut-il\u202f?')).toBe('<p>Un fonds vaut 100.</p><p class="qa-demande">Combien vaut-il\u202f?</p>');
    expect(withQuestion('Calcule 15 - 5 + 3. Donne un entier.')).toBe('<p class="qa-demande">Calcule 15 - 5 + 3. Donne un entier.</p>');
    expect(withQuestion('Une année dure 365,25 jours.', true)).toBe('Une année dure 365,25 jours.');
  });
  it('leaves a closing quotation mark with the sentence it closes', () => {
    expect(withQuestion('<p>«\u202fLa prime est de 11\u202f%.\u202f» Quel est le problème\u202f?</p>'))
      .toBe('<p>«\u202fLa prime est de 11\u202f%.\u202f»</p><p class="qa-demande">Quel est le problème\u202f?</p>');
    expect(withQuestion('<p>«\u202fPourquoi vous\u202f?\u202f» Que réponds-tu\u202f?</p>'))
      .toBe('<p>«\u202fPourquoi vous\u202f?\u202f»</p><p class="qa-demande">Que réponds-tu\u202f?</p>');
  });
  it('never cuts inside a formula or a tag', () => {
    const formula = '<span class="katex">a. b</span>';
    expect(withQuestion(`<p>Que vaut ${formula} ici\u202f?</p>`)).toBe(`<p class="qa-demande">Que vaut ${formula} ici\u202f?</p>`);
    expect(withQuestion('<p>On note <em>X. Y</em> le gain. Combien\u202f?</p>')).toBe('<p>On note <em>X. Y</em> le gain.</p><p class="qa-demande">Combien\u202f?</p>');
  });
  it('leaves an initial and what asks nothing as they are', () => {
    expect(withQuestion('<p>Que dit M. Martin\u202f?</p>')).toBe('<p class="qa-demande">Que dit M. Martin\u202f?</p>');
    expect(withQuestion('<p>Un fait.</p><p>Classe ces lignes.</p>')).toBe('<p>Un fait.</p><p>Classe ces lignes.</p>');
    expect(withQuestion('Que vaut ceci\u202f?<ul><li>un</li></ul>')).toBe('Que vaut ceci\u202f?<ul><li>un</li></ul>');
    expect(withQuestion(`<p>${'mot '.repeat(80)}\u202f?</p>`)).toBe(`<p>${'mot '.repeat(80)}\u202f?</p>`);
    expect(withQuestion(null)).toBe('');
  });
});
