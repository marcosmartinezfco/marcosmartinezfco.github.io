import { mulberry32 } from './random';

/** Two break points on a stick of length 1. */
export type Breaks = [number, number];

/** `n` sticks, each broken at two uniform random points, from a fixed seed. */
export function breakSticks(seed: number, n: number): Breaks[] {
	const random = mulberry32(seed);
	return Array.from({ length: n }, (): Breaks => [random(), random()]);
}

/** The three pieces make a triangle when each one is shorter than half the stick. */
export function makesTriangle([first, second]: Breaks): boolean {
	const low = Math.min(first, second);
	const high = Math.max(first, second);
	return [low, high - low, 1 - high].every((piece) => piece < 0.5);
}

/** Share of the sticks whose pieces make a triangle. */
export const triangleShare = (sticks: Breaks[]): number =>
	sticks.filter(makesTriangle).length / sticks.length;
