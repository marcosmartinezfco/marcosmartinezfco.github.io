/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import Bayes from './Bayes.astro';
import BrokenStick from './BrokenStick.astro';
import Counting from './Counting.astro';
import DicePairs from './DicePairs.astro';
import Distributions from './Distributions.astro';
import Hats from './Hats.astro';
import LoadedDie from './LoadedDie.astro';
import RunningAverage from './RunningAverage.astro';
import Spread from './Spread.astro';
import Walk from './Walk.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	Bayes,
	BrokenStick,
	Counting,
	DicePairs,
	Distributions,
	Hats,
	LoadedDie,
	RunningAverage,
	Spread,
	Walk,
};
