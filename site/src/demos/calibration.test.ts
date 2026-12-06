import { describe, expect, it } from 'vitest';

import { calibrationBins, simulateMarkets } from './calibration';

const bigBins = (slope: number) =>
	calibrationBins(simulateMarkets(5, 60000, slope)).filter((bin) => bin.count > 1500);

describe('calibration bins', () => {
	it('puts a calibrated market on the diagonal', () => {
		for (const bin of bigBins(1)) expect(Math.abs(bin.frequency - bin.meanPrice)).toBeLessThan(0.03);
	});

	it('lifts likely events above their price when the market is timid', () => {
		const high = bigBins(1.5).filter((bin) => bin.meanPrice > 0.7);
		expect(high.length).toBeGreaterThan(0);
		for (const bin of high) expect(bin.frequency).toBeGreaterThan(bin.meanPrice + 0.03);
	});

	it('pulls likely events below their price when the market is overconfident', () => {
		for (const bin of bigBins(0.6).filter((b) => b.meanPrice > 0.7)) {
			expect(bin.frequency).toBeLessThan(bin.meanPrice - 0.03);
		}
	});

	it('counts every market once', () => {
		const total = calibrationBins(simulateMarkets(2, 1000, 1)).reduce((sum, bin) => sum + bin.count, 0);
		expect(total).toBe(1000);
	});
});
