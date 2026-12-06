import { cumulative, normalSamples } from './gaussian';

/** Returns with no pattern in them: standard normal noise scaled to 1%. */
export function noiseReturns(seed: number, n: number): number[] {
	return normalSamples(seed, n).map((z) => z * 0.01);
}

/** Position that peeks: long when this bar's own return is positive, so it knows the future. */
export const peekingPositions = (returns: number[]): number[] => returns.map((r) => Math.sign(r));

/** Position that waits: acts on the previous bar's return only. */
export const honestPositions = (returns: number[]): number[] =>
	returns.map((_, index) => (index === 0 ? 0 : Math.sign(returns[index - 1] ?? 0)));

/** Running profit of holding `positions` through `returns`. */
export function equityCurve(positions: number[], returns: number[]): number[] {
	return cumulative(returns.map((r, index) => r * (positions[index] ?? 0)));
}
