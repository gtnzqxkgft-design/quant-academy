// Today's review queue from the manifest (notions and their pools) and the learner's state.

import type { Manifest } from '../content/types';
import { buildQueue, catalogOf, type Queue } from '../engine/review/queue';
import { reviewSeconds, type LearnerState } from './learner';

export function todayQueue(manifest: Manifest, learner: LearnerState, now: Date): Queue {
  return buildQueue(learner.notions, catalogOf(manifest), now, reviewSeconds(learner));
}
