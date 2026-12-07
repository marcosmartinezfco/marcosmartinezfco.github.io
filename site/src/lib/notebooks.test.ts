import { describe, expect, it } from 'vitest';

import { summarise } from './notebooks';

const notebook = (cells: { cell_type: string; source: string | string[] }[]) => JSON.stringify({ cells });

describe('summarise', () => {
	it('takes the heading as title and the next paragraph as description', () => {
		const json = notebook([
			{ cell_type: 'markdown', source: ['# Price a dice game\n', '\n', 'Simulate the reroll game.'] },
			{ cell_type: 'code', source: 'print(1)' },
		]);
		expect(summarise(json, 'price.ipynb')).toEqual({
			title: 'Price a dice game',
			description: 'Simulate the reroll game.',
		});
	});

	it('falls back to the file name when there is no markdown', () => {
		const json = notebook([{ cell_type: 'code', source: 'print(1)' }]);
		expect(summarise(json, 'price.ipynb')).toEqual({ title: 'price.ipynb', description: '' });
	});

	it('writes the description and title as plain text, without markdown marks', () => {
		const json = notebook([
			{
				cell_type: 'markdown',
				source: [
					'# The *Ch 1* `drill`\n',
					'\n',
					'Read Blitzstein, *Introduction to Probability*, **chapter 1** and [notes](https://x.y).',
				],
			},
		]);
		expect(summarise(json, 'd.ipynb')).toEqual({
			title: 'The Ch 1 drill',
			description: 'Read Blitzstein, Introduction to Probability, chapter 1 and notes.',
		});
	});
});
