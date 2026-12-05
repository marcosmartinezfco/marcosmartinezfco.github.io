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
});
