/** Where the editorial direction's pages live while it is being compared. */
export const ROOT = '/directions/editorial';

/** The one lesson this direction renders itself; other lessons open on the real site. */
export const SAMPLE_LESSON = 'quant-interviews/expected-value';

export const lessonHref = (id: string): string =>
	id === SAMPLE_LESSON ? `${ROOT}/lesson/` : `/courses/${id}/`;
