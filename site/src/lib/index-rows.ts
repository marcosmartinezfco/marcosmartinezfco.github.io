/** The landing index: posts, courses and lessons merged into one table, newest first. */
import { isoDate } from './dates';

type IndexKind = 'Writing' | 'Course' | 'Lesson' | 'Project';

export interface IndexItem {
	title: string;
	kind: IndexKind;
	href: string;
	/** Items without a date (courses, lessons) sort after dated ones and show `note` instead. */
	date?: Date;
	note?: string;
}

export interface IndexRow {
	date: string;
	title: string;
	kind: IndexKind;
	href: string;
}

/** Dated items newest first, then undated ones in the order given. */
export function indexRows(items: IndexItem[]): IndexRow[] {
	const dated = items
		.filter((item) => item.date)
		.sort((a, b) => (b.date?.valueOf() ?? 0) - (a.date?.valueOf() ?? 0));
	const undated = items.filter((item) => !item.date);
	return [...dated, ...undated].map((item) => ({
		date: item.date ? isoDate(item.date) : (item.note ?? ''),
		title: item.title,
		kind: item.kind,
		href: item.href,
	}));
}
