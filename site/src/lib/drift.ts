/** The maths behind the drifting contour figure: smooth noise, wavy lines and a pull toward the cursor. */

export type Point = [number, number];

export interface Cursor {
	x: number;
	y: number;
}

export interface ContourOptions {
	/** Which line, from 0 to `lines - 1`. */
	line: number;
	lines: number;
	width: number;
	height: number;
	/** Seconds since the figure started. */
	time: number;
	cursor?: Cursor | undefined;
}

const fraction = (value: number): number => value - Math.floor(value);
const hash = (n: number): number => fraction(Math.sin(n * 127.1) * 43758.5453);

/** Smooth value noise in [0, 1): the same input always gives the same output, and nearby inputs stay close. */
export function noise(x: number, seed = 0): number {
	const cell = Math.floor(x);
	const t = x - cell;
	const ease = t * t * (3 - 2 * t);
	const a = hash(cell + seed * 57.3);
	const b = hash(cell + 1 + seed * 57.3);
	return a + (b - a) * ease;
}

/** How fast the lines drift right now: a slowly wandering number around 0.045. */
export const driftAt = (time: number): number => 0.03 + 0.03 * noise(time * 0.2, 7);

const STEP = 8;
const REACH_X = 90;
const REACH_Y = 45;

/** Lines bend toward a nearby cursor, strongest right under it and fading with distance. */
function pull(x: number, y: number, cursor: Cursor | undefined): number {
	if (!cursor) return 0;
	const dx = (x - cursor.x) / REACH_X;
	const dy = (y - cursor.y) / REACH_Y;
	const strength = 0.45 * Math.exp(-(dx * dx + dy * dy) / 2);
	return (cursor.y - y) * strength;
}

/** The points of one wavy line, sampled every few units across the figure. */
export function contour({ line, lines, width, height, time, cursor }: ContourOptions): Point[] {
	const middle = height / 2;
	const spread = height * 0.62;
	const base = middle + spread * (line / Math.max(lines - 1, 1) - 0.5);
	const drift = driftAt(time);
	const points: Point[] = [];
	for (let x = 0; x <= width; x += STEP) {
		const band = (noise(x * 0.004 + time * drift * 4, 99) - 0.5) * height * 0.35;
		const grain = (noise(x * 0.012 + time * drift * 9, line * 0.37 + 1) - 0.5) * height * 0.16;
		const y = base + band + grain;
		points.push([x, y + pull(x, y, cursor)]);
	}
	return points;
}

/** An SVG path through the points, rounded to one decimal to keep the markup small. */
export const toPath = (points: Point[]): string =>
	points.map(([x, y], index) => `${index === 0 ? 'M' : 'L'}${x.toFixed(1)},${y.toFixed(1)}`).join('');
