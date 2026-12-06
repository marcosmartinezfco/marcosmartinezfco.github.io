import { mulberry32 } from './random';
import { normalDraws, quantile, sharpe } from './stats';

/** Two years of daily returns with 1% volatility and a true Sharpe ratio of 1.5, from a fixed seed. */
export function twoYearBacktest(seed: number): number[] {
	const daily = 1.5 / Math.sqrt(252);
	return normalDraws(mulberry32(seed), 504).map((z) => (daily + z) * 0.01);
}

/** Sharpe ratios of `reps` resamples (with replacement) of the same length, ascending. */
export function bootstrapSharpes(returns: number[], seed: number, reps: number): number[] {
	const random = mulberry32(seed);
	const n = returns.length;
	const out = Array.from({ length: reps }, () =>
		sharpe(Array.from({ length: n }, () => returns[Math.floor(random() * n)] ?? 0)),
	);
	return out.sort((a, b) => a - b);
}

/** The 2.5% and 97.5% quantiles of the bootstrap Sharpe ratios. */
export const percentileInterval = (sorted: number[]): [number, number] => [
	quantile(sorted, 0.025),
	quantile(sorted, 0.975),
];

/** Standard error of an annualised Sharpe ratio over `years` years: sqrt((1 + SR² / (2 × 252)) / years). */
export const sharpeStandardError = (annualSharpe: number, years: number): number =>
	Math.sqrt((1 + annualSharpe ** 2 / (2 * 252)) / years);
