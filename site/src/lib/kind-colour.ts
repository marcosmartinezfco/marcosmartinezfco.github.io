/** One colour per kind of item, used by the index rows and the course step list. */
const colours: Record<string, string> = {
	writing: 'text-lavender',
	course: 'text-mint',
	lesson: 'text-peach',
	project: 'text-pink',
};

export function kindColour(kind: string): string {
	return colours[kind.toLowerCase()] ?? 'text-peach';
}
