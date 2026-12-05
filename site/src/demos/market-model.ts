import { mulberry32 } from './random';

/** One day's return, in percent, for the market and for a signal. */
export interface Point {
	market: number;
	signal: number;
}

/** The market model `signal = alpha + beta * market + noise`. */
export interface Model {
	alpha: number;
	beta: number;
}

const MARKET_SD = 3;
const NOISE_SD = 1.5;

/** A standard normal draw from two uniform draws (Box-Muller). */
export function normalDraw(random: () => number): number {
	const radius = Math.sqrt(-2 * Math.log(1 - random()));
	return radius * Math.cos(2 * Math.PI * random());
}

/** `days` of market and signal returns from a fixed seed, built from the given model. */
export function simulateReturns(seed: number, days: number, model: Model): Point[] {
	const random = mulberry32(seed);
	return Array.from({ length: days }, (): Point => {
		const market = MARKET_SD * normalDraw(random);
		return { market, signal: model.alpha + model.beta * market + NOISE_SD * normalDraw(random) };
	});
}

const mean = (values: number[]): number => values.reduce((sum, value) => sum + value, 0) / values.length;

interface Moments {
	marketMean: number;
	signalMean: number;
	covariance: number;
	marketVariance: number;
	signalVariance: number;
}

function moments(points: Point[]): Moments {
	const marketMean = mean(points.map((point) => point.market));
	const signalMean = mean(points.map((point) => point.signal));
	const sums = { covariance: 0, marketVariance: 0, signalVariance: 0 };
	for (const { market, signal } of points) {
		sums.covariance += (market - marketMean) * (signal - signalMean);
		sums.marketVariance += (market - marketMean) ** 2;
		sums.signalVariance += (signal - signalMean) ** 2;
	}
	return { marketMean, signalMean, ...sums };
}

/** Least-squares beta (covariance over variance) and alpha (what is left of the average). */
export function fitMarketModel(points: Point[]): Model {
	const { marketMean, signalMean, covariance, marketVariance } = moments(points);
	const beta = covariance / marketVariance;
	return { alpha: signalMean - beta * marketMean, beta };
}

/** The signal with `ratio` units of the market sold against it. */
export function hedge(points: Point[], ratio: number): Point[] {
	return points.map(({ market, signal }) => ({ market, signal: signal - ratio * market }));
}

/** Correlation between the market and the signal. */
export function correlation(points: Point[]): number {
	const { covariance, marketVariance, signalVariance } = moments(points);
	return covariance / Math.sqrt(marketVariance * signalVariance);
}
