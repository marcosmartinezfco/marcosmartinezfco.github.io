/** Turns a lesson's `requires` into lesson ids and finds its neighbours in study order. */

import { two } from './site';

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

interface Resource {
	title: string;
	chapters: string;
	use: string;
}

export interface Part {
	title: string;
	lessons: string[];
	weeks?: [number, number] | undefined;
	resources?: Resource[] | undefined;
	interview?: boolean | undefined;
}

/** Lesson ids in study order: parts in order, then the lessons of each part in order. */
export const studyOrder = (parts: Part[]): string[] => parts.flatMap((part) => part.lessons);

/** Parts with `<course>/<lesson>` ids, keeping only visible lessons and dropping parts left empty. */
export function visibleParts(courseId: string, parts: Part[], visible: Set<string>): Part[] {
	return parts
		.map((part) => ({
			...part,
			lessons: part.lessons.map((id) => `${courseId}/${id}`).filter((id) => visible.has(id)),
		}))
		.filter((part) => part.lessons.length > 0);
}

export interface RoutineItem {
	task: string;
	minutes: number;
	every: 'day' | 'week';
	from_week?: number | undefined;
}

export const weeksLabel = ([first, last]: [number, number]): string =>
	first === last ? `Week ${String(first)}` : `Weeks ${String(first)}–${String(last)}`;

/** How often a routine item comes, and the week it starts when that is not the first. */
export function every(item: RoutineItem): string {
	const start = item.from_week ? `, from week ${String(item.from_week)}` : '';
	return `${String(item.minutes)} min every ${item.every}${start}`;
}

/** Margin numbers of the course page sections; the routine, when there is one, takes the first. */
export function sectionNumbers(hasRoutine: boolean): { routine: string; steps: string; tryIt: string } {
	const first = hasRoutine ? 2 : 1;
	return { routine: '01', steps: two(first), tryIt: two(first + 1) };
}

/** Drills are read-and-practise pages: only the other kinds have a video. */
export const hasVideo = (kind: string): boolean => kind !== 'drill';
