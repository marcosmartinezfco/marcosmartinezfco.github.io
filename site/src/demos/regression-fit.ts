import { mulberry32 } from './random';
import { mean, normalDraws } from './stats';
import { type Point, scaler } from './svg';

export interface Fit {
	slope: number;
	intercept: number;
	r2: number;
}

/** Least-squares line: slope = cov(x, y) / var(x), and R² = 1 - residual sum of squares / total. */
export function fitLine(points: Point[]): Fit {
	const mx = mean(points.map(([x]) => x));
	const my = mean(points.map(([, y]) => y));
	const sxy = points.reduce((sum, [x, y]) => sum + (x - mx) * (y - my), 0);
	const sxx = points.reduce((sum, [x]) => sum + (x - mx) ** 2, 0);
	const slope = sxy / sxx;
	const intercept = my - slope * mx;
	const residual = points.reduce((sum, [x, y]) => sum + (y - intercept - slope * x) ** 2, 0);
	const total = points.reduce((sum, [, y]) => sum + (y - my) ** 2, 0);
	return { slope, intercept, r2: 1 - residual / total };
}

/** 20 points around the line y = 1 + 0.5 x, with x from 0 to 7.6 and noise of standard deviation 1. */
export function basePoints(seed: number): Point[] {
	const noise = normalDraws(mulberry32(seed), 20);
	return noise.map((e, index): Point => [index * 0.4, 1 + 0.5 * index * 0.4 + e]);
}

/** The base points plus one far-right point at x = 9 whose height is `y`. */
export const withMovablePoint = (points: Point[], y: number): Point[] => [...points, [9, y]];

export interface RegressionView {
	dots: Point[];
	line: [Point, Point];
	fit: Fit;
}

const X = scaler([0, 10], [8, 96]);
const Y = scaler([-4, 10], [52, 4]);

/** Points and fitted line in SVG units when the movable point sits at height `y`. */
export function regressionView(base: Point[], y: number): RegressionView {
	const points = withMovablePoint(base, y);
	const fit = fitLine(points);
	const end = (x: number): Point => [X(x), Y(fit.intercept + fit.slope * x)];
	return { dots: points.map(([x, py]): Point => [X(x), Y(py)]), line: [end(0), end(10)], fit };
}
