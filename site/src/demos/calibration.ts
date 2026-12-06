import { normalSamples } from './gaussian';
import { mulberry32 } from './random';

/** A market's price shortly before it closed and whether the event happened. */
export interface Market {
	price: number;
	happened: boolean;
}

/** One bin of the calibration curve: the average price, how often the event happened, and the count. */
export interface CalibrationBin {
	meanPrice: number;
	frequency: number;
	count: number;
}

const logistic = (x: number): number => 1 / (1 + Math.exp(-x));

/**
 * `n` markets whose log-odds of the price are spread out. The true chance is the price's log-odds
 * times `slope`: 1 is a calibrated market, above 1 the market is timid, below 1 it is overconfident.
 */
export function simulateMarkets(seed: number, n: number, slope: number): Market[] {
	const random = mulberry32(seed + 1);
	return normalSamples(seed, n).map((z) => {
		const logOdds = 2 * z;
		return { price: logistic(logOdds), happened: random() < logistic(slope * logOdds) };
	});
}

/** Ten equal-width price bins; empty bins are left out. */
export function calibrationBins(markets: Market[]): CalibrationBin[] {
	const bins = Array.from({ length: 10 }, () => ({ price: 0, happened: 0, count: 0 }));
	for (const market of markets) {
		const bin = bins[Math.min(Math.floor(market.price * 10), 9)];
		if (bin) {
			bin.price += market.price;
			bin.happened += market.happened ? 1 : 0;
			bin.count += 1;
		}
	}
	return bins
		.filter((bin) => bin.count > 0)
		.map((bin) => ({
			meanPrice: bin.price / bin.count,
			frequency: bin.happened / bin.count,
			count: bin.count,
		}));
}
