import { describe } from 'vitest';
import { HAS_GOLDEN, checkCases } from './parity';

describe.runIf(HAS_GOLDEN)('parité du correcteur avec Python', () => checkCases(3, 4));
