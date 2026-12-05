/** Turns a lesson's `requires` into lesson ids and finds its neighbours in study order. */

/** `requires` entries name a lesson in the same course, or `<course>/<lesson>` for another one. */
export const resolveRequire = (courseId: string, required: string): string =>
	required.includes('/') ? required : `${courseId}/${required}`;

export interface Neighbours {
	step: number;
	previous: string | undefined;
	next: string | undefined;
}

/** 1-based step number plus the previous and next lesson ids in `order`. */
export function neighbours(order: string[], lessonId: string): Neighbours {
	const index = order.indexOf(lessonId);
	return { step: index + 1, previous: order[index - 1], next: order[index + 1] };
}
