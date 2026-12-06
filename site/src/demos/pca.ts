import { mulberry32 } from './random';
import { mean, normalDraws } from './stats';
import type { Point } from './svg';

/** A 2 by 2 covariance matrix [[xx, xy], [xy, yy]]. */
export interface Covariance {
	xx: number;
	yy: number;
	xy: number;
}

/** The covariance of the worked example: variances 4 and 3, covariance 2. */
export const EXAMPLE: Covariance = { xx: 4, yy: 3, xy: 2 };

/** `n` points with covariance `EXAMPLE`: x = 2 z1 and y = z1 + sqrt(2) z2 for independent normals. */
export function correlatedCloud(seed: number, n: number): Point[] {
	const draws = normalDraws(mulberry32(seed), 2 * n);
	return Array.from({ length: n }, (_, index): Point => {
		const z1 = draws[2 * index] ?? 0;
		const z2 = draws[2 * index + 1] ?? 0;
		return [2 * z1, z1 + Math.SQRT2 * z2];
	});
}

/** Sample covariance of points (divides by n - 1). */
export function covariance(points: Point[]): Covariance {
	const mx = mean(points.map(([x]) => x));
	const my = mean(points.map(([, y]) => y));
	const total = points.reduce(
		(sum, [x, y]) => ({
			xx: sum.xx + (x - mx) ** 2,
			yy: sum.yy + (y - my) ** 2,
			xy: sum.xy + (x - mx) * (y - my),
		}),
		{ xx: 0, yy: 0, xy: 0 },
	);
	const scale = points.length - 1;
	return { xx: total.xx / scale, yy: total.yy / scale, xy: total.xy / scale };
}

export interface Axes {
	/** The two eigenvalues, largest first: the variance along each principal axis. */
	values: [number, number];
	/** Angle of the first principal axis from the x axis, in degrees. */
	angle: number;
}

/** Eigenvalues and the angle of the first eigenvector of a 2 by 2 covariance matrix. */
export function principalAxes({ xx, yy, xy }: Covariance): Axes {
	const centre = (xx + yy) / 2;
	const radius = Math.hypot((xx - yy) / 2, xy);
	return {
		values: [centre + radius, centre - radius],
		angle: (0.5 * Math.atan2(2 * xy, xx - yy) * 180) / Math.PI,
	};
}
