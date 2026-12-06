import { describe, expect, it } from 'vitest';

import { DONE, expectedSteps, flipSequence, flipsUntilTwoHeads, nextState } from './markov';
import { mulberry32 } from './random';

describe('markov chain', () => {
	it('moves along heads and falls back on tails', () => {
		expect(nextState(0, true)).toBe(1);
		expect(nextState(1, true)).toBe(DONE);
		expect(nextState(1, false)).toBe(0);
		expect(nextState(DONE, false)).toBe(DONE);
	});

	it('flips the same way for the same seed', () => {
		expect(flipSequence(5, 10)).toEqual(flipSequence(5, 10));
	});

	it('solves two heads in a row: 6 flips from the start, 4 after one head', () => {
		const [start, afterHead] = expectedSteps([
			[0.5, 0.5],
			[0.5, 0],
		]);
		expect(start).toBeCloseTo(6);
		expect(afterHead).toBeCloseTo(4);
	});

	it('solves heads then tails: 4 flips from the start', () => {
		const [start] = expectedSteps([
			[0.5, 0.5],
			[0, 0.5],
		]);
		expect(start).toBeCloseTo(4);
	});

	it('simulation agrees with the algebra', () => {
		const random = mulberry32(11);
		const flips = Array.from({ length: 30000 }, () => flipsUntilTwoHeads(random));
		const average = flips.reduce((sum, value) => sum + value, 0) / flips.length;
		expect(average).toBeCloseTo(6, 0);
	});
});
