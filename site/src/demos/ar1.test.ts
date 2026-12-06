import { describe, expect, it } from 'vitest';

import { ar1Series, autocorrelation } from './ar1';
import { normalSamples } from './gaussian';

const shocks = normalSamples(11, 20000);

describe('ar1', () => {
	it('has no autocorrelation when phi is 0', () => {
		expect(Math.abs(autocorrelation(ar1Series(0, shocks), 1))).toBeLessThan(0.03);
	});

	it('has lag-1 autocorrelation close to phi and phi squared at lag 2', () => {
		const series = ar1Series(0.5, shocks);
		expect(Math.abs(autocorrelation(series, 1) - 0.5)).toBeLessThan(0.03);
		expect(Math.abs(autocorrelation(series, 2) - 0.25)).toBeLessThan(0.03);
	});

	it('goes negative for a negative phi', () => {
		expect(autocorrelation(ar1Series(-0.3, shocks), 1)).toBeLessThan(-0.25);
	});

	it('measures an alternating series as negative at lag 1', () => {
		expect(autocorrelation([1, -1, 1, -1, 1, -1, 1, -1], 1)).toBeCloseTo(-0.875);
	});
});
