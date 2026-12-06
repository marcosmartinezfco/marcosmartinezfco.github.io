import { linePath, type Point, scaler } from './svg';

/** The two assets of the demo: volatilities 20% and 10% a year. */
export const VOL_RISKY = 0.2;
export const VOL_SAFE = 0.1;

/** Two assets: their volatilities and the correlation between them. */
export interface Pair {
	vol1: number;
	vol2: number;
	rho: number;
}

/** Variance of a mix with weight `w` in the first asset and `1 - w` in the second. */
export function portfolioVariance(w: number, { vol1, vol2, rho }: Pair): number {
	return w ** 2 * vol1 ** 2 + (1 - w) ** 2 * vol2 ** 2 + 2 * w * (1 - w) * rho * vol1 * vol2;
}

/** The weight in the first asset that minimises the variance (derivative set to zero). */
export function minVarianceWeight({ vol1, vol2, rho }: Pair): number {
	return (vol2 ** 2 - rho * vol1 * vol2) / (vol1 ** 2 + vol2 ** 2 - 2 * rho * vol1 * vol2);
}

export interface PortfolioView {
	path: string;
	marker: Point;
	weight: number;
	volatility: number;
}

const WEIGHTS = { from: -0.5, to: 1.5 };
const X = scaler([WEIGHTS.from, WEIGHTS.to], [10, 96]);
const Y = scaler([0, 0.35], [52, 4]);

/** Curve of volatility against weight for a correlation, in SVG units, with its minimum. */
export function portfolioView(rho: number): PortfolioView {
	const steps = 80;
	const volatility = (w: number) => Math.sqrt(portfolioVariance(w, { vol1: VOL_RISKY, vol2: VOL_SAFE, rho }));
	const points = Array.from({ length: steps + 1 }, (_, index): Point => {
		const w = WEIGHTS.from + ((WEIGHTS.to - WEIGHTS.from) * index) / steps;
		return [X(w), Y(volatility(w))];
	});
	const weight = minVarianceWeight({ vol1: VOL_RISKY, vol2: VOL_SAFE, rho });
	return {
		path: linePath(points),
		marker: [X(weight), Y(volatility(weight))],
		weight,
		volatility: volatility(weight),
	};
}
