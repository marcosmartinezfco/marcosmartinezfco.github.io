/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import Ar1Series from './Ar1Series.astro';
import BestOfMany from './BestOfMany.astro';
import BrokenStick from './BrokenStick.astro';
import CalibrationCurve from './CalibrationCurve.astro';
import CostDrag from './CostDrag.astro';
import LoadedDie from './LoadedDie.astro';
import LookAhead from './LookAhead.astro';
import LuckBand from './LuckBand.astro';
import RunningAverage from './RunningAverage.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	Ar1Series,
	BestOfMany,
	BrokenStick,
	CalibrationCurve,
	CostDrag,
	LoadedDie,
	LookAhead,
	LuckBand,
	RunningAverage,
};
