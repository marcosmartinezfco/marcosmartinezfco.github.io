/** Dates as people read them on the site, e.g. "5 December 2026". */
export function longDate(date: Date): string {
	return date.toLocaleDateString('en-GB', {
		day: 'numeric',
		month: 'long',
		year: 'numeric',
		timeZone: 'UTC',
	});
}

/** The machine-readable form for a `<time datetime>` attribute. */
export function isoDate(date: Date): string {
	return date.toISOString().slice(0, 10);
}
