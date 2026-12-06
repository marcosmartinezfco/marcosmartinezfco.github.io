import { describe, expect, it } from 'vitest';

import { bestP, bestSharpes, chanceOfAFluke, searchNoise } from './snooping';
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

	it('puts the best Sharpe of 30 no-edge strategies over 4 years near 1.0, rarely above 1.5', () => {
		const best = bestSharpes(2026, { strategies: 30, days: 1461 }, 400);
		expect(quantile(best, 0.5)).toBeGreaterThan(0.9);
		expect(quantile(best, 0.5)).toBeLessThan(1.1);
		expect(quantile(best, 0.95)).toBeGreaterThan(1.4);
		expect(quantile(best, 0.95)).toBeLessThan(1.6);
	});
});
