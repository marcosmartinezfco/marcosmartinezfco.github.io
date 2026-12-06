import { cumulative, mean, normalSamples } from './gaussian';

/** A strategy that flips between long and short on a weak signal: its gross returns and its turnover. */
export interface Strategy {
	gross: number[];
	turnover: number[];
}

const HOURLY_VOLATILITY = 0.005;

/**
 * `n` bars of a strategy whose signal has correlation `rho` with the next return. The position is the sign
 * of the signal, so it flips often and every flip trades two units.
 */
export function simulateStrategy(seed: number, n: number, rho: number): Strategy {
	const shocks = normalSamples(seed, 2 * n);
	const returns = shocks.slice(0, n);
	const noise = shocks.slice(n);
	const signal = returns.map((z, index) => rho * z + Math.sqrt(1 - rho * rho) * (noise[index] ?? 0));
	const positions = signal.map((s) => Math.sign(s));
	return {
		gross: returns.map((z, index) => (positions[index] ?? 0) * z * HOURLY_VOLATILITY),
		turnover: positions.map((p, index) =>
			index === 0 ? Math.abs(p) : Math.abs(p - (positions[index - 1] ?? 0)),
		),
	};
}

/** Running profit after paying `cost` (a fraction, 0.0001 = 1 bp) on every unit traded. */
export function netEquity(strategy: Strategy, cost: number): number[] {
	return cumulative(strategy.gross.map((g, index) => g - cost * (strategy.turnover[index] ?? 0)));
}

/** The cost per unit traded at which the average net return is exactly zero. */
export function breakEvenCost(strategy: Strategy): number {
	return mean(strategy.gross) / mean(strategy.turnover);
}
