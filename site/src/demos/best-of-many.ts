import { annualisedSharpe, normalSamples } from './gaussian';

/** Sharpe ratios of one strategy on the data it was picked from and on fresh data. */
export interface Trial {
	inSample: number;
	outOfSample: number;
}

const DAYS = 126;
const PERIODS_PER_YEAR = 252;

/** `count` strategies that are pure noise: half a year of daily returns to pick from, half a year to test on. */
export function randomTrials(seed: number, count: number): Trial[] {
	const noise = normalSamples(seed, count * 2 * DAYS);
	return Array.from({ length: count }, (_, index) => {
		const start = index * 2 * DAYS;
		return {
			inSample: annualisedSharpe(noise.slice(start, start + DAYS), PERIODS_PER_YEAR),
			outOfSample: annualisedSharpe(noise.slice(start + DAYS, start + 2 * DAYS), PERIODS_PER_YEAR),
		};
	});
}

/** The trial with the highest in-sample Sharpe ratio. */
export function bestInSample(trials: Trial[]): Trial {
	return trials.reduce(
		(best, trial) => (trial.inSample > best.inSample ? trial : best),
		trials[0] ?? { inSample: 0, outOfSample: 0 },
	);
}
