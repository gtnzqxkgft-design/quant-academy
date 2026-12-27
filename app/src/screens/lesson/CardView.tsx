// Picks the component of a card (types: V2.md §3.3).

import { FileCard } from './FileCard';
import { WorkCard } from './WorkCard';
import { MissionCard, PythonCard, QuestionCard, ReadCard, RecapCard, StepsCard, type CardProps } from './cards';

export function CardView(props: CardProps & { meta?: string }) {
  const { card } = props;
  switch (card.kind) {
    case 'intro':
      return <ReadCard {...props} />;
    case 'exemple':
    case 'estompe':
    case 'demonstration':
      return <StepsCard {...props} />;
    case 'python':
      return <PythonCard {...props} />;
    case 'recap':
      return <RecapCard {...props} />;
    case 'mission':
      return <MissionCard {...props} />;
    case 'fichier':
      return card.fichier ? <FileCard {...props} file={card.fichier} /> : <ReadCard {...props} />;
    case 'travail':
      return <WorkCard {...props} />;
    default:
      return card.ref ? <QuestionCard {...props} /> : <ReadCard {...props} />;
  }
}
