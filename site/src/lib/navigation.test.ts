import { describe, expect, it } from 'vitest';

import { indexRows } from './index-rows';
import { doneCount, shortcutTarget } from './keys';
import { listed, splitTitle, two } from './site';

const bindings = { A: '/a/', C: '/c/', W: '/w/' };

describe('shortcutTarget', () => {
	it('follows a bound key in either case', () => {
		expect(shortcutTarget({ key: 'c', modified: false, typing: false }, bindings)).toBe('/c/');
		expect(shortcutTarget({ key: 'W', modified: false, typing: false }, bindings)).toBe('/w/');
	});
	it('ignores modified keys, typing and unbound keys', () => {
		expect(shortcutTarget({ key: 'a', modified: true, typing: false }, bindings)).toBeUndefined();
		expect(shortcutTarget({ key: 'a', modified: false, typing: true }, bindings)).toBeUndefined();
		expect(shortcutTarget({ key: 'x', modified: false, typing: false }, bindings)).toBeUndefined();
		expect(shortcutTarget({ key: 'Enter', modified: false, typing: false }, bindings)).toBeUndefined();
	});
});

describe('doneCount', () => {
	it('counts only the ids marked done', () => {
		expect(doneCount(['a', 'b', 'c'], (id) => id !== 'b')).toBe(2);
	});
});

describe('indexRows', () => {
	it('puts dated items newest first, then undated ones in order with their note', () => {
		const rows = indexRows([
			{ title: 'Course', kind: 'Course', href: '/c/', note: '4 steps' },
			{ title: 'Old post', kind: 'Writing', href: '/o/', date: new Date('2026-01-02') },
			{ title: 'Second course', kind: 'Course', href: '/c2/', note: '28 steps' },
			{ title: 'New post', kind: 'Writing', href: '/n/', date: new Date('2026-12-05') },
		]);
		expect(rows.map((row) => row.title)).toEqual(['New post', 'Old post', 'Course', 'Second course']);
		expect(rows.map((row) => row.date)).toEqual(['2026-12-05', '2026-01-02', '4 steps', '28 steps']);
	});
});

describe('splitTitle', () => {
	it('sets the last word apart for the pixel face', () => {
		expect(splitTitle('Expected value')).toEqual({ lead: 'Expected', pixel: 'value' });
		expect(splitTitle('Probability')).toEqual({ lead: '', pixel: 'Probability' });
	});
});

describe('site helpers', () => {
	it('never lists the example course', () => {
		expect(listed({ id: 'example' })).toBe(false);
		expect(listed({ id: 'quant-interviews' })).toBe(true);
	});
	it('pads step numbers to two digits', () => {
		expect(two(2)).toBe('02');
		expect(two(12)).toBe('12');
	});
});
