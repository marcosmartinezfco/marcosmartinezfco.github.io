import { describe, expect, it } from 'vitest';

import { bootstrapSharpes, percentileInterval, sharpeStandardError, twoYearBacktest } from './bootstrap';
import { mean, sd, sharpe } from './stats';

describe('bootstrap of a Sharpe ratio', () => {
	it('resamples reproducibly and returns ascending values', () => {
		const returns = twoYearBacktest(2026);
		const a = bootstrapSharpes(returns, 1, 50);
		expect(a).toEqual(bootstrapSharpes(returns, 1, 50));
		expect(a).toEqual([...a].sort((x, y) => x - y));
	});

	it('centres the bootstrap Sharpes on the sample Sharpe', () => {
		const returns = twoYearBacktest(2026);
		expect(Math.abs(mean(bootstrapSharpes(returns, 7, 1000)) - sharpe(returns))).toBeLessThan(0.02);
	});

	it('has a bootstrap spread close to the formula 0.71 for two years', () => {
		const spread = sd(bootstrapSharpes(twoYearBacktest(2026), 7, 2000));
		expect(Math.abs(spread - sharpeStandardError(1.5, 2))).toBeLessThan(0.02);
	});

	it('gives a standard error of 0.709 for a Sharpe of 1.5 over two years', () => {
		expect(sharpeStandardError(1.5, 2)).toBeCloseTo(0.7087, 4);
	});

	it('gives an interval that holds the sample Sharpe', () => {
		const returns = twoYearBacktest(2026);
		const [low, high] = percentileInterval(bootstrapSharpes(returns, 7, 2000));
		expect(low).toBeLessThan(sharpe(returns));
		expect(high).toBeGreaterThan(sharpe(returns));
	});
});
