import { describe, expect, it } from 'vitest';

import { type Kind, shapeOf } from './distributions';

const total = (values: number[]) => values.reduce((sum, value) => sum + value, 0);
const meanOf = (heights: number[]) => total(heights.map((height, x) => height * x)) / total(heights);

describe('distributions', () => {
	it('binomial chances add to one and match n × p', () => {
		const shape = shapeOf('binomial', 10, 0.5);
		expect(total(shape.heights)).toBeCloseTo(1);
		expect(meanOf(shape.heights)).toBeCloseTo(shape.mean);
		expect(shape.heights[5]).toBeCloseTo(252 / 1024);
	});

	it('geometric: the first success comes after 1/p tries on average (6 for a die)', () => {
		const shape = shapeOf('geometric', 1 / 6, 0);
		expect(shape.mean).toBeCloseTo(6);
		expect(shape.heights[1]).toBeCloseTo(1 / 6);
		expect(shape.heights[0]).toBe(0);
	});

	it('geometric heights follow the long-run mean on a wide grid', () => {
		const shape = shapeOf('geometric', 0.5, 0);
		expect(meanOf(shape.heights)).toBeCloseTo(2, 4);
	});

	it('poisson chances add to one and match λ', () => {
		const shape = shapeOf('poisson', 4, 0);
		expect(total(shape.heights)).toBeCloseTo(1, 3);
		expect(meanOf(shape.heights)).toBeCloseTo(4, 2);
		expect(shape.heights[0]).toBeCloseTo(Math.exp(-4));
	});

	it('normal density adds to one over the grid and is centred on the mean', () => {
		const shape = shapeOf('normal', 12, 2);
		expect(total(shape.heights)).toBeCloseTo(1, 3);
		expect(meanOf(shape.heights)).toBeCloseTo(12, 3);
		expect(shape.variance).toBe(4);
	});

	it('reports the variance of each kind', () => {
		const cases: [Kind, number, number, number][] = [
			['binomial', 10, 0.5, 2.5],
			['geometric', 0.5, 0, 2],
			['poisson', 4, 0, 4],
		];
		for (const [kind, first, second, variance] of cases) {
			expect(shapeOf(kind, first, second).variance).toBeCloseTo(variance);
		}
	});
});
