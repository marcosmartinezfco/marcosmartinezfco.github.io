export type Kind = 'binomial' | 'geometric' | 'poisson' | 'normal';

export interface Slider {
	label: string;
	min: number;
	max: number;
	step: number;
	start: number;
}
export interface Spec {
	name: string;
	question: string;
	first: Slider;
	second?: Slider;
}

/** The sliders each distribution needs, and the question it answers. */
export const specs: Record<Kind, Spec> = {
	binomial: {
		name: 'Binomial',
		question: 'Successes in n tries, each with chance p',
		first: { label: 'n (tries)', min: 1, max: 24, step: 1, start: 10 },
		second: { label: 'p (chance each try)', min: 0.05, max: 0.95, step: 0.05, start: 0.5 },
	},
	geometric: {
		name: 'Geometric',
		question: 'Tries until the first success, each with chance p',
		first: { label: 'p (chance each try)', min: 0.1, max: 0.9, step: 0.05, start: 0.3 },
	},
	poisson: {
		name: 'Poisson',
		question: 'Events in a fixed time, at an average of λ',
		first: { label: 'λ (average events)', min: 0.5, max: 12, step: 0.5, start: 4 },
	},
	normal: {
		name: 'Normal',
		question: 'A bell curve around its mean with spread σ',
		first: { label: 'mean', min: 4, max: 16, step: 1, start: 10 },
		second: { label: 'σ (spread)', min: 1, max: 5, step: 0.5, start: 2.5 },
	},
};

export const GRID = 25;

export interface Shape {
	heights: number[];
	mean: number;
	variance: number;
}

function binomial(n: number, p: number): Shape {
	let chance = (1 - p) ** n;
	const heights: number[] = [];
	for (let k = 0; k < GRID; k++) {
		heights.push(k <= n ? chance : 0);
		chance *= k < n ? ((n - k) / (k + 1)) * (p / (1 - p)) : 0;
	}
	return { heights, mean: n * p, variance: n * p * (1 - p) };
}

function geometric(p: number): Shape {
	const heights = Array.from({ length: GRID }, (_, k) => (k === 0 ? 0 : (1 - p) ** (k - 1) * p));
	return { heights, mean: 1 / p, variance: (1 - p) / p ** 2 };
}

function poisson(lambda: number): Shape {
	let chance = Math.exp(-lambda);
	const heights: number[] = [];
	for (let k = 0; k < GRID; k++) {
		heights.push(chance);
		chance *= lambda / (k + 1);
	}
	return { heights, mean: lambda, variance: lambda };
}

function normal(mean: number, sigma: number): Shape {
	const density = (x: number) =>
		Math.exp(-((x - mean) ** 2) / (2 * sigma ** 2)) / (sigma * Math.sqrt(2 * Math.PI));
	return { heights: Array.from({ length: GRID }, (_, x) => density(x)), mean, variance: sigma ** 2 };
}

/** Heights at 0, 1, …, 24 with the exact mean and variance. Heights are chances, except for the normal (density). */
export function shapeOf(kind: Kind, first: number, second: number): Shape {
	if (kind === 'binomial') return binomial(first, second);
	if (kind === 'geometric') return geometric(first);
	if (kind === 'poisson') return poisson(first);
	return normal(first, second);
}
