import { describe, expect, it } from 'vitest';

import { bestP, bestSharpes, chanceOfAFluke, LUCK_CEILING_RUN, searchNoise } from './snooping';
import { mean, quantile } from './stats';

describe('data snooping on random strategies', () => {
	it('gives the same search for the same seed', () => {
		expect(searchNoise(5, 10, 50).zScores).toEqual(searchNoise(5, 10, 50).zScores);
	});

	it('finds an impressive-looking winner among 200 strategies with no edge', () => {
		const search = searchNoise(9, 200, 252);
		expect(search.zScores[search.best]).toBeCloseTo(2.61, 2);
		expect(bestP(search)).toBeCloseTo(0.009, 3);
		expect(search.curves[0]).toHaveLength(51);
		expect(search.curves[search.best]?.at(-1)).toBeCloseTo(40.3, 1);
	});

	it('has 200 random strategies average out near zero', () => {
		expect(Math.abs(mean(searchNoise(9, 200, 252).zScores))).toBeLessThan(0.3);
	});

	it('puts the chance of a p of 0.01 or better in 200 tries at 86.6%', () => {
		expect(chanceOfAFluke(200, 0.01)).toBeCloseTo(0.866, 3);
		expect(0.99 ** 200).toBeCloseTo(0.134, 3);
	});

	it("puts the luck ceiling of 30 no-edge strategies over 4 years near the notebook's 1.49, the median at 1.0", () => {
		const { seed, shape, reps } = LUCK_CEILING_RUN;
		const best = bestSharpes(seed, shape, reps);
		// A different random draw from the notebook's, so the ceiling lands within simulation noise of 1.49.
		expect(Math.abs(quantile(best, 0.95) - 1.49)).toBeLessThan(0.05);
		expect(quantile(best, 0.5)).toBeCloseTo(1.0, 1);
	}, 30_000); // 2000 repeats of 30 strategies take several seconds on CI runners
});
