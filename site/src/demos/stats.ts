export const mean = (values: number[]): number => values.reduce((sum, v) => sum + v, 0) / values.length;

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
