export const mean = (values: number[]): number => values.reduce((sum, v) => sum + v, 0) / values.length;

/** Sample standard deviation (divides by n - 1). */
export function sd(values: number[]): number {
	const centre = mean(values);
	const squares = values.reduce((sum, v) => sum + (v - centre) ** 2, 0);
	return Math.sqrt(squares / (values.length - 1));
}

/** Standard normal draws from a uniform generator (Box-Muller). */
export function normalDraws(random: () => number, n: number): number[] {
	const out: number[] = [];
	while (out.length < n) {
		const radius = Math.sqrt(-2 * Math.log(1 - random()));
		const angle = 2 * Math.PI * random();
		out.push(radius * Math.cos(angle), radius * Math.sin(angle));
	}
	return out.slice(0, n);
}

/** Standard normal cumulative distribution (Abramowitz and Stegun 7.1.26, error below 1.5e-7). */
function normalCdf(z: number): number {
	const x = Math.abs(z) / Math.SQRT2;
	const t = 1 / (1 + 0.3275911 * x);
	const poly =
		t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
	const erf = 1 - poly * Math.exp(-x * x);
	return z >= 0 ? 0.5 * (1 + erf) : 0.5 * (1 - erf);
}

/** Chance of a normal draw above `value` when its mean and standard deviation are given. */
export const normalTail = (value: number, centre: number, spread: number): number =>
	1 - normalCdf((value - centre) / spread);

/** Two-sided p-value of a z-score. */
export const twoSidedP = (z: number): number => 2 * (1 - normalCdf(Math.abs(z)));

/** Annualised Sharpe ratio of daily returns (no risk-free rate). */
export const sharpe = (daily: number[], periods = 252): number =>
	(mean(daily) / sd(daily)) * Math.sqrt(periods);

/** The q-quantile (0 to 1) of an ascending sorted list. */
export const quantile = (sorted: number[], q: number): number =>
	sorted[Math.min(sorted.length - 1, Math.floor(q * sorted.length))] ?? Number.NaN;

/** Counts of `values` in `bins` equal bins between `low` and `high`. */
export function histogram(values: number[], [low, high]: [number, number], bins: number): number[] {
	const counts = Array.from({ length: bins }, () => 0);
	for (const v of values) {
		const bin = Math.min(bins - 1, Math.max(0, Math.floor(((v - low) / (high - low)) * bins)));
		counts[bin] = (counts[bin] ?? 0) + 1;
	}
	return counts;
}
