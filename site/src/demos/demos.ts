/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import BetaAlpha from './BetaAlpha.astro';
import BrokenStick from './BrokenStick.astro';
import KellyPaths from './KellyPaths.astro';
import LoadedDie from './LoadedDie.astro';
import MockRound from './MockRound.astro';
import RunningAverage from './RunningAverage.astro';
import SignalPitch from './SignalPitch.astro';
import WalkForward from './WalkForward.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	BetaAlpha,
	BrokenStick,
	KellyPaths,
	LoadedDie,
	MockRound,
	RunningAverage,
	SignalPitch,
	WalkForward,
};
