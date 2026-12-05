import { describe, expect, it } from 'vitest';

import { contour, driftAt, noise, toPath } from './drift';

const size = { lines: 9, width: 400, height: 100 };

describe('noise', () => {
	it('stays in [0, 1) and repeats for the same input', () => {
		for (let x = 0; x < 50; x += 0.37) {
			const value = noise(x, 3);
			expect(value).toBeGreaterThanOrEqual(0);
			expect(value).toBeLessThan(1);
			expect(noise(x, 3)).toBe(value);
		}
	});

	it('changes only a little between nearby inputs', () => {
		expect(Math.abs(noise(10.001) - noise(10))).toBeLessThan(0.01);
	});
});

describe('driftAt', () => {
	it('wanders between 0.03 and 0.06', () => {
		for (let time = 0; time < 100; time += 1.3) {
			expect(driftAt(time)).toBeGreaterThanOrEqual(0.03);
			expect(driftAt(time)).toBeLessThan(0.06);
		}
	});
});

describe('contour', () => {
	it('spans the whole width', () => {
		const points = contour({ ...size, line: 4, time: 0 });
		expect(points[0]?.[0]).toBe(0);
		expect(points.at(-1)?.[0]).toBe(400);
	});

	it('pulls a line toward a cursor sitting just below it', () => {
		const still = contour({ ...size, line: 4, time: 0 });
		const middle = still[25];
		if (!middle) throw new Error('no point');
		const cursor = { x: middle[0], y: middle[1] + 20 };
		const pulled = contour({ ...size, line: 4, time: 0, cursor })[25];
		expect(pulled?.[1]).toBeGreaterThan(middle[1]);
	});

	it('leaves lines far from the cursor alone', () => {
		const still = contour({ ...size, line: 4, time: 0 });
		const pulled = contour({ ...size, line: 4, time: 0, cursor: { x: 0, y: 50 } });
		expect(pulled.at(-1)?.[1]).toBeCloseTo(still.at(-1)?.[1] ?? 0, 2);
	});
});

describe('toPath', () => {
	it('moves to the first point and draws lines to the rest', () => {
		expect(
			toPath([
				[0, 1],
				[8, 2.25],
			]),
		).toBe('M0.0,1.0L8.0,2.3');
	});
});
