import { mean } from './gaussian';

/** AR(1) series: each value is `phi` times the previous one plus a fresh shock. */
export function ar1Series(phi: number, shocks: number[]): number[] {
	let previous = 0;
	return shocks.map((shock) => {
		previous = phi * previous + shock;
		return previous;
	});
}

/** Sample autocorrelation at `lag`. */
export function autocorrelation(values: number[], lag: number): number {
	const centre = mean(values);
	const deviations = values.map((v) => v - centre);
	const total = deviations.reduce((sum, d) => sum + d * d, 0);
	const lagged = deviations.slice(lag).reduce((sum, d, index) => sum + d * (deviations[index] ?? 0), 0);
	return lagged / total;
}
