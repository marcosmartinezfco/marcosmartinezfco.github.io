import { mulberry32 } from './random';

/** `n` standard normal numbers (Box-Muller) from a fixed seed. */
export function normalSamples(seed: number, n: number): number[] {
	const random = mulberry32(seed);
	const out: number[] = [];
	while (out.length < n) {
		const radius = Math.sqrt(-2 * Math.log(1 - random()));
		const angle = 2 * Math.PI * random();
		out.push(radius * Math.cos(angle), radius * Math.sin(angle));
	}
	return out.slice(0, n);
}

export const mean = (values: number[]): number => values.reduce((sum, v) => sum + v, 0) / values.length;

export function standardDeviation(values: number[]): number {
	const centre = mean(values);
	return Math.sqrt(values.reduce((sum, v) => sum + (v - centre) ** 2, 0) / (values.length - 1));
}

/** Sharpe ratio with `periods` returns per year: mean over standard deviation, times the root of periods. */
export function annualisedSharpe(returns: number[], periods: number): number {
	return (mean(returns) / standardDeviation(returns)) * Math.sqrt(periods);
}

/** Running total of a list of returns. */
export function cumulative(values: number[]): number[] {
	let total = 0;
	return values.map((value) => (total += value));
}
