import { linePath, type Point, scaler } from './svg';

/** Log-likelihood of `heads` in `flips` when the chance of heads is `p`. */
export const logLikelihood = (p: number, heads: number, flips: number): number =>
	heads * Math.log(p) + (flips - heads) * Math.log(1 - p);

/** Standard error of the estimate heads / flips: sqrt(p (1 - p) / n). */
export function standardError(heads: number, flips: number): number {
	const p = heads / flips;
	return Math.sqrt((p * (1 - p)) / flips);
}

/** Likelihood of p relative to its peak, so the best p scores 1. */
export function relativeLikelihood(p: number, heads: number, flips: number): number {
	return Math.exp(logLikelihood(p, heads, flips) - logLikelihood(heads / flips, heads, flips));
}

/** The range of p whose relative likelihood is at least exp(-1.92) = 0.147, a 95% likelihood interval. */
export function likelihoodInterval(heads: number, flips: number): [number, number] {
	const cutoff = Math.exp(-1.92);
	const grid = Array.from({ length: 999 }, (_, index) => (index + 1) / 1000);
	const inside = grid.filter((p) => relativeLikelihood(p, heads, flips) >= cutoff);
	return [inside[0] ?? Number.NaN, inside.at(-1) ?? Number.NaN];
}

export interface LikelihoodView {
	path: string;
	peakX: number;
	band: [number, number];
	heads: number;
	interval: [number, number];
}

const X = scaler([0, 1], [8, 96]);
const Y = scaler([0, 1], [50, 4]);

/** The curve for `flips` flips of which 70% (rounded) land heads, in SVG units. */
export function likelihoodView(flips: number): LikelihoodView {
	const heads = Math.round(0.7 * flips);
	const points = Array.from({ length: 199 }, (_, index): Point => {
		const p = (index + 1) / 200;
		return [X(p), Y(relativeLikelihood(p, heads, flips))];
	});
	const interval = likelihoodInterval(heads, flips);
	return {
		path: linePath(points),
		peakX: X(heads / flips),
		band: [X(interval[0]), X(interval[1])],
		heads,
		interval,
	};
}
