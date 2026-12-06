import { describe, expect, it } from 'vitest';

import { annualisedSharpe, cumulative, mean, normalSamples, standardDeviation } from './gaussian';

describe('normal samples', () => {
	it('repeats for the same seed', () => {
		expect(normalSamples(5, 11)).toEqual(normalSamples(5, 11));
	});

	it('has mean 0 and standard deviation 1', () => {
		const samples = normalSamples(1, 20000);
		expect(Math.abs(mean(samples))).toBeLessThan(0.03);
		expect(Math.abs(standardDeviation(samples) - 1)).toBeLessThan(0.03);
	});
});

describe('summaries', () => {
	it('scales the Sharpe ratio by the root of the periods', () => {
		expect(annualisedSharpe([1, 3], 4)).toBeCloseTo((2 / Math.SQRT2) * 2);
	});

	it('adds returns up', () => {
		expect(cumulative([1, 2, -1])).toEqual([1, 3, 2]);
	});
});
