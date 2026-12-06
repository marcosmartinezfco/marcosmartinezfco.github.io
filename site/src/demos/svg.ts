export type Point = [number, number];

/** An SVG path through the points. */
export const linePath = (points: Point[]): string =>
	points.map(([x, y], index) => `${index === 0 ? 'M' : 'L'}${x.toFixed(2)},${y.toFixed(2)}`).join(' ');

/** A function that maps a value from the `from` range onto the `to` range. */
export const scaler =
	([from0, from1]: [number, number], [to0, to1]: [number, number]) =>
	(value: number): number =>
		to0 + ((value - from0) / (from1 - from0)) * (to1 - to0);
