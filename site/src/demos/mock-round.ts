/** One round of a mock interview day. */
export interface Round {
	name: string;
	minutes: number;
}

/** A round placed on the clock, in seconds from the start of the day. */
export interface Slot {
	name: string;
	start: number;
	end: number;
}

/** The practice day used on the lesson page: 60 minutes. */
export const PRACTICE_DAY: Round[] = [
	{ name: 'Brain teasers', minutes: 10 },
	{ name: 'Probability', minutes: 15 },
	{ name: 'Statistics', minutes: 15 },
	{ name: 'Pandas coding', minutes: 15 },
	{ name: 'Project pitch', minutes: 5 },
];

/** Place the rounds one after another. */
export function schedule(rounds: Round[]): Slot[] {
	let clock = 0;
	return rounds.map(({ name, minutes }): Slot => {
		const slot = { name, start: clock, end: clock + minutes * 60 };
		clock = slot.end;
		return slot;
	});
}

/** The index of the round running at `elapsed` seconds, or -1 once the day is over. */
export function roundAt(slots: Slot[], elapsed: number): number {
	return slots.findIndex((slot) => elapsed >= slot.start && elapsed < slot.end);
}

/** Seconds as `mm:ss`. */
export function formatClock(seconds: number): string {
	const whole = Math.max(0, Math.ceil(seconds));
	const minutes = Math.floor(whole / 60);
	return `${String(minutes).padStart(2, '0')}:${String(whole % 60).padStart(2, '0')}`;
}
