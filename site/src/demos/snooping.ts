import { mulberry32 } from './random';
import { mean, normalDraws, sd, sharpe, twoSidedP } from './stats';

/** Daily volatility of every random strategy: 1%. Their true mean return is zero. */
const DAILY_VOL = 0.01;

/** z-score of the mean daily return: mean / (sd / sqrt(n)). */
const zScore = (returns: number[]): number => mean(returns) / (sd(returns) / Math.sqrt(returns.length));

/** Daily returns of strategies that have no edge at all. */
const noiseStrategies = (random: () => number, strategies: number, days: number): number[][] =>
	Array.from({ length: strategies }, () => normalDraws(random, days).map((z) => z * DAILY_VOL));

export interface Search {
	/** Cumulative return in percent at the end of each week, per strategy. */
	curves: number[][];
	zScores: number[];
	/** Index of the strategy with the highest z-score. */
	best: number;
}

/** Try `strategies` random strategies over `days` days and find the best-looking one. */
export function searchNoise(seed: number, strategies: number, days: number): Search {
	const all = noiseStrategies(mulberry32(seed), strategies, days);
	const zScores = all.map(zScore);
	const curves = all.map((returns) => {
		let total = 0;
		const weekly = [0];
		returns.forEach((r, day) => {
			total += r * 100;
			if ((day + 1) % 5 === 0) weekly.push(total);
		});
		return weekly;
	});
	return { curves, zScores, best: zScores.indexOf(Math.max(...zScores)) };
}

/** Two-sided p-value of the best z-score in a search. */
export const bestP = ({ zScores, best }: Search): number => twoSidedP(zScores[best] ?? 0);

/** Chance that at least one of `tries` independent tests reaches p-value `p` when none has an edge. */
export const chanceOfAFluke = (tries: number, p: number): number => 1 - (1 - p) ** tries;

/** How many strategies, and how many days of returns each. */
export interface Shape {
	strategies: number;
	days: number;
}

/** The best annualised Sharpe (365 days a year, as for crypto) among `strategies` no-edge strategies, `reps` times, ascending. */
export function bestSharpes(seed: number, { strategies, days }: Shape, reps: number): number[] {
	const random = mulberry32(seed);
	const best = Array.from({ length: reps }, () =>
		Math.max(...noiseStrategies(random, strategies, days).map((returns) => sharpe(returns, 365))),
	);
	return best.sort((a, b) => a - b);
}

/** The luck-ceiling run for the edge-or-luck lesson: 30 strategies over four years, 2000 repeats, the course seed. */
export const LUCK_CEILING_RUN = { seed: 2026, shape: { strategies: 30, days: 1461 }, reps: 2000 } as const;
