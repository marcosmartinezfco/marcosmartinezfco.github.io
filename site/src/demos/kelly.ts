import { mulberry32 } from './random';

/** Kelly fraction of wealth to bet when a win pays `odds` to 1 and has probability `p`: p - (1 - p) / odds. */
export function kellyFraction(p: number, odds = 1): number {
	return p - (1 - p) / odds;
}

/** Expected log growth per bet of wealth for an even-odds bet of fraction `f` that wins with probability `p`. */
export function growthRate(p: number, f: number): number {
	return p * Math.log(1 + f) + (1 - p) * Math.log(1 - f);
}

/** `n` even-odds bets that each win with probability `p`, from a fixed seed. */
export function coinFlips(seed: number, n: number, p: number): boolean[] {
	const random = mulberry32(seed);
	return Array.from({ length: n }, () => random() < p);
}

/** Wealth after each bet when a fraction `f` of wealth is staked every time, starting from 1. */
export function wealthPath(flips: boolean[], f: number): number[] {
	let wealth = 1;
	return flips.map((win) => {
		wealth *= win ? 1 + f : 1 - f;
		return wealth;
	});
}

/** Sharpe ratio of the best mix of two signals with Sharpe ratios `first` and `second` and correlation `rho`. */
export function combinedSharpe(first: number, second: number, rho: number): number {
	return Math.sqrt((first ** 2 - 2 * rho * first * second + second ** 2) / (1 - rho ** 2));
}
