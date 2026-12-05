/** Reads what a lesson page shows about a notebook: its title and a one-line description. */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

import { REPO } from './site';

export interface NotebookSummary {
	title: string;
	description: string;
}

interface Cell {
	cell_type: string;
	source: string | string[];
}

/** Title from the first markdown heading, description from the first paragraph after it. */
export function summarise(notebookJson: string, fallbackTitle: string): NotebookSummary {
	const cells = (JSON.parse(notebookJson) as { cells: Cell[] }).cells;
	const markdown = cells.find((cell) => cell.cell_type === 'markdown');
	const text = markdown ? [markdown.source].flat().join('') : '';
	const lines = text
		.split('\n')
		.map((line) => line.trim())
		.filter(Boolean);
	const heading = lines.find((line) => line.startsWith('#'));
	const description = lines.find((line) => !line.startsWith('#')) ?? '';
	return { title: heading ? heading.replace(/^#+\s*/, '') : fallbackTitle, description };
}

export interface NotebookLinks extends NotebookSummary {
	file: string;
	colab: string;
	download: string;
	github: string;
}

/** Summary plus the three actions for a notebook in `courses/<lessonId>/`. */
export function notebookLinks(folder: string, lessonId: string, file: string): NotebookLinks {
	const path = `courses/${lessonId}/${file}`;
	return {
		...summarise(readFileSync(join(folder, file), 'utf8'), file),
		file,
		colab: `https://colab.research.google.com/github/${REPO}/blob/main/${path}`,
		download: `https://raw.githubusercontent.com/${REPO}/main/${path}`,
		github: `https://github.com/${REPO}/blob/main/${path}`,
	};
}
