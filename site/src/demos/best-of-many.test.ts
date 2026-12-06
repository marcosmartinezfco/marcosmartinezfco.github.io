import { describe, expect, it } from 'vitest';

import { bestInSample, randomTrials } from './best-of-many';
import { mean } from './gaussian';

describe('best of many', () => {
	it('finds an impressive in-sample winner among 200 noise strategies', () => {
		expect(bestInSample(randomTrials(1, 200)).inSample).toBeGreaterThan(2);
	});

	it('loses the edge on fresh data, on average', () => {
		const outcomes = Array.from({ length: 40 }, (_, seed) => bestInSample(randomTrials(seed, 200)));
		expect(mean(outcomes.map((o) => o.inSample))).toBeGreaterThan(3);
		expect(Math.abs(mean(outcomes.map((o) => o.outOfSample)))).toBeLessThan(0.6);
	});

	it('repeats for the same seed', () => {
		expect(randomTrials(4, 5)).toEqual(randomTrials(4, 5));
	});
});
