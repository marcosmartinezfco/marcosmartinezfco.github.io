/** How a dot in the hero grid reacts to the pointer: it grows, brightens and is pushed away. */

export interface DotResponse {
	/** 0 when out of reach, 1 right under the pointer. */
	strength: number;
	/** Offset that pushes the dot away from the pointer, in pixels. */
	dx: number;
	dy: number;
}

/** Response of a dot at offset (`dx`, `dy`) from the pointer, within `reach` pixels. */
export function dotResponse(dx: number, dy: number, reach: number): DotResponse {
	const distance = Math.hypot(dx, dy);
	if (distance >= reach || distance === 0) return { strength: distance === 0 ? 1 : 0, dx: 0, dy: 0 };
	const strength = (1 - distance / reach) ** 2;
	const push = strength * 6;
	return { strength, dx: (dx / distance) * push, dy: (dy / distance) * push };
}
