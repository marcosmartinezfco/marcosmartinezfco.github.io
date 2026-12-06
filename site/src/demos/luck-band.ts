import { annualisedSharpe, cumulative, normalSamples } from './gaussian';

/** One year of daily returns for each of `paths` strategies with no edge at all. */
export function zeroEdgeYears(seed: number, paths: number, dailyVolatility: number): number[][] {
	const noise = normalSamples(seed, paths * 365);
	return Array.from({ length: paths }, (_, index) =>
		noise.slice(index * 365, (index + 1) * 365).map((z) => z * dailyVolatility),
	);
}

/** Annualised Sharpe ratio (365 days a year) of each path. */
export const sharpeRatios = (years: number[][]): number[] => years.map((year) => annualisedSharpe(year, 365));

/** Running profit of each path. */
export const equityPaths = (years: number[][]): number[][] => years.map((year) => cumulative(year));

/** Value at fraction `q` (0 to 1) of the sorted values, by linear interpolation. */
export function quantile(values: number[], q: number): number {
	const sorted = [...values].sort((a, b) => a - b);
	const position = q * (sorted.length - 1);
	const low = Math.floor(position);
	const high = Math.ceil(position);
	return (sorted[low] ?? 0) + ((sorted[high] ?? 0) - (sorted[low] ?? 0)) * (position - low);
}
