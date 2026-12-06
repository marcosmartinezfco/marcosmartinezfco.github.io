import { describe, expect, it } from 'vitest';

import { correlation, fitMarketModel, hedge, simulateReturns } from './market-model';

const worked = [
	{ market: 1, signal: 2 },
	{ market: -2, signal: -3 },
	{ market: 3, signal: 5 },
	{ market: -1, signal: -1 },
	{ market: 4, signal: 6 },
];

describe('market model', () => {
	it('gives beta 1.5 and alpha 0.3 for the worked example', () => {
		const { alpha, beta } = fitMarketModel(worked);
		expect(beta).toBeCloseTo(1.5, 10);
		expect(alpha).toBeCloseTo(0.3, 10);
	});

	it('leaves 0.5, 0, 0.5, 0.5, 0 once 1.5 units of the market are sold', () => {
		const left = hedge(worked, 1.5).map((point) => point.signal);
		left.forEach((value, index) => {
			expect(value).toBeCloseTo([0.5, 0, 0.5, 0.5, 0][index] ?? Number.NaN, 10);
		});
	});

	it('gives the same returns for the same seed', () => {
		const model = { alpha: 0.05, beta: 1.2 };
		expect(simulateReturns(7, 30, model)).toEqual(simulateReturns(7, 30, model));
	});

	it('recovers the model that built the returns', () => {
		const { alpha, beta } = fitMarketModel(simulateReturns(2026, 20000, { alpha: 0.05, beta: 1.2 }));
		expect(Math.abs(beta - 1.2)).toBeLessThan(0.02);
		expect(Math.abs(alpha - 0.05)).toBeLessThan(0.05);
	});

	it('removes the correlation with the market when the hedge ratio is the fitted beta', () => {
		const points = simulateReturns(2026, 250, { alpha: 0.05, beta: 1.2 });
		const { beta } = fitMarketModel(points);
		expect(correlation(points)).toBeGreaterThan(0.5);
		expect(Math.abs(correlation(hedge(points, beta)))).toBeLessThan(1e-9);
	});
});
