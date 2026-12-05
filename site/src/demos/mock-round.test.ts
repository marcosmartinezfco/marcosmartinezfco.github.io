import { describe, expect, it } from 'vitest';

import { formatClock, PRACTICE_DAY, roundAt, schedule } from './mock-round';

describe('mock round clock', () => {
	const slots = schedule(PRACTICE_DAY);

	it('fills 60 minutes with five rounds', () => {
		expect(slots).toHaveLength(5);
		expect(slots.at(-1)?.end).toBe(3600);
	});

	it('starts each round when the last one ends', () => {
		slots.slice(1).forEach((slot, index) => {
			expect(slot.start).toBe(slots[index]?.end);
		});
	});

	it('finds the running round', () => {
		expect(roundAt(slots, 0)).toBe(0);
		expect(roundAt(slots, 599)).toBe(0);
		expect(roundAt(slots, 600)).toBe(1);
		expect(roundAt(slots, 3599)).toBe(4);
		expect(roundAt(slots, 3600)).toBe(-1);
	});

	it('formats seconds as mm:ss', () => {
		expect(formatClock(0)).toBe('00:00');
		expect(formatClock(65)).toBe('01:05');
		expect(formatClock(599.2)).toBe('10:00');
		expect(formatClock(-3)).toBe('00:00');
	});
});
