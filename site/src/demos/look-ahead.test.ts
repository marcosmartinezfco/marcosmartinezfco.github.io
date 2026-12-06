import { describe, expect, it } from 'vitest';

import { equityCurve, honestPositions, noiseReturns, peekingPositions } from './look-ahead';

describe('look-ahead', () => {
	const returns = noiseReturns(7, 1000);

	it('makes money every bar when it peeks', () => {
		const curve = equityCurve(peekingPositions(returns), returns);
		expect(curve.at(-1)).toBeGreaterThan(5);
		expect(curve.every((value, index) => index === 0 || value >= (curve[index - 1] ?? 0))).toBe(true);
	});

	it('earns about nothing on noise when it waits', () => {
		const curve = equityCurve(honestPositions(returns), returns);
		expect(Math.abs(curve.at(-1) ?? 0)).toBeLessThan(0.5);
	});

	it('shifts the honest position by one bar', () => {
		expect(honestPositions([0.1, -0.2, 0.3])).toEqual([0, 1, -1]);
	});
});
